from __future__ import annotations

from dataclasses import dataclass

from myopia_twin.inference.abstention import (
    FitSupportStatus,
    decide_fit_support_status,
)
from myopia_twin.inference.confidence import (
    FitQualitySnapshot,
    FitSupport,
    ProfileDiagnostics,
    determine_fit_support,
    identifiability_warnings,
    low_confidence_reasons,
)
from myopia_twin.inference.constrained_fit import (
    ConstrainedFitVisit,
    FittedParams,
    ForecastBundle,
    _forecast_bundle,
    _keratometry_for_visit,
    _profile_gap_ratio,
    _search_best_candidate,
    _visit_provenance_reasons,
)
from myopia_twin.inference.profile_boxes import (
    FeasibleBoxes,
    ParameterInterval,
    build_feasible_boxes,
)
from myopia_twin.model.minimal import ChildParams, MinimalState, PopulationParams
from myopia_twin.synthetic.cohort import population_with_beta_c_library


@dataclass(frozen=True)
class AdmissibleSetMember:
    child: ChildParams
    objective_value: float
    relative_objective_gap: float
    last_state: MinimalState
    forecast_12_24_36m: ForecastBundle


@dataclass(frozen=True)
class SetValuedFitResult:
    regime: str
    support: FitSupport
    support_status: FitSupportStatus
    population: PopulationParams
    best_child: ChildParams | None
    best_last_state: MinimalState | None
    best_objective_value: float | None
    admissible_theta: FeasibleBoxes | None
    feasible_boxes: FeasibleBoxes | None
    admissible_members: tuple[AdmissibleSetMember, ...]
    fitted_params: FittedParams | None
    identifiability_warnings: tuple[str, ...]
    provenance_warnings: tuple[str, ...]
    low_confidence_reasons: tuple[str, ...]
    last_visit_age_years: float
    last_visit_keratometry_D: float
    profile_diagnostics: ProfileDiagnostics
    forecast_12_24_36m: ForecastBundle | None

    @property
    def forecasts_12_24_36m(self) -> ForecastBundle | None:
        return self.forecast_12_24_36m


AdmissibleThetaSet = FeasibleBoxes


def _fitted_params_for_best(
    *,
    regime: str,
    support: FitSupport,
    baseline_visit: ConstrainedFitVisit,
    population: PopulationParams,
    best_child: ChildParams,
) -> FittedParams:
    return FittedParams(
        axial_length_mm_0=baseline_visit.axial_length_mm,
        non_axial_offset_D_0=(
            baseline_visit.spherical_equivalent_D
            + population.gamma_L_D_per_mm * baseline_visit.axial_length_mm
        ),
        mu0_mm_per_month=best_child.mu0_mm_per_month,
        q_eff_per_month=best_child.q_eff_per_month,
        response_gain_mm_per_month=best_child.response_gain_mm_per_month,
        drive_parameter_kind=(
            "mu0_restricted"
            if regime == "C" or support.xi_supported
            else "net_drive_surrogate"
        ),
        q_eff_estimated=support.q_eff_supported,
        response_gain_estimated=support.xi_supported,
    )


def _blocked_result(
    *,
    regime: str,
    support: FitSupport,
    population: PopulationParams,
    visits: tuple[ConstrainedFitVisit, ...],
    identifiability: tuple[str, ...],
    provenance_warnings: tuple[str, ...],
    blocked_reasons: tuple[str, ...],
) -> SetValuedFitResult:
    decision = decide_fit_support_status(
        support=support,
        feasible_boxes=None,
        identifiability_warnings=identifiability,
        provenance_warnings=provenance_warnings,
        low_confidence_reasons=blocked_reasons,
        blocked_reasons=blocked_reasons,
    )
    return SetValuedFitResult(
        regime=regime,
        support=support,
        support_status=decision.status,
        population=population,
        best_child=None,
        best_last_state=None,
        best_objective_value=None,
        admissible_theta=None,
        feasible_boxes=None,
        admissible_members=(),
        fitted_params=None,
        identifiability_warnings=identifiability,
        provenance_warnings=provenance_warnings,
        low_confidence_reasons=decision.reasons,
        last_visit_age_years=visits[-1].age_years,
        last_visit_keratometry_D=_keratometry_for_visit(visits[-1], population),
        profile_diagnostics=ProfileDiagnostics(),
        forecast_12_24_36m=None,
    )


def fit_feasible_set(
    *,
    regime: str,
    visits: tuple[ConstrainedFitVisit, ...],
    beta_c_library_key: str = "class_agnostic_default",
    sigma_axial_length_mm: float = 0.05,
    sigma_spherical_equivalent_D: float = 0.50,
    huber_delta: float = 1.5,
    coarse_grid_points: int = 9,
    refine_grid_points: int = 7,
    objective_gap_ratio: float = 0.05,
    contraction_threshold_ratio: float = 0.25,
    min_profile_gap_ratio: float = 0.001,
) -> SetValuedFitResult:
    if regime not in {"C", "D"}:
        raise ValueError("fit_feasible_set only supports regimes C and D")
    if not visits:
        raise ValueError("at least one visit is required")
    if objective_gap_ratio < 0.0:
        raise ValueError("objective_gap_ratio must be non-negative")

    ordered_visits = tuple(sorted(visits, key=lambda item: item.age_years))
    layer, population = population_with_beta_c_library(beta_c_library_key)
    support = determine_fit_support(regime, ordered_visits, population)
    provenance_warnings = _visit_provenance_reasons(ordered_visits)

    try:
        best, evaluations = _search_best_candidate(
            visits=ordered_visits,
            regime=regime,
            population=population,
            support=support,
            box=layer.child_parameter_box,
            sigma_axial_length_mm=sigma_axial_length_mm,
            sigma_spherical_equivalent_D=sigma_spherical_equivalent_D,
            huber_delta=huber_delta,
            coarse_points=coarse_grid_points,
            refine_points=refine_grid_points,
        )
    except ValueError as exc:
        identifiability = identifiability_warnings(support, ProfileDiagnostics())
        return _blocked_result(
            regime=regime,
            support=support,
            population=population,
            visits=ordered_visits,
            identifiability=identifiability,
            provenance_warnings=provenance_warnings,
            blocked_reasons=(
                "no_feasible_candidate_under_physiologic_constraints",
                str(exc),
            ),
        )

    scale = max(1.0, best.objective_value)
    admissible_members: list[AdmissibleSetMember] = []
    admissible_children: list[ChildParams] = []
    for evaluation in evaluations:
        relative_gap = (evaluation.objective_value - best.objective_value) / scale
        if relative_gap > objective_gap_ratio + 1e-12:
            continue
        admissible_children.append(evaluation.child)
        admissible_members.append(
            AdmissibleSetMember(
                child=evaluation.child,
                objective_value=evaluation.objective_value,
                relative_objective_gap=relative_gap,
                last_state=evaluation.states[-1],
                forecast_12_24_36m=_forecast_bundle(
                    last_state=evaluation.states[-1],
                    last_visit=ordered_visits[-1],
                    child=evaluation.child,
                    population=population,
                    regime=regime,
                    support=support,
                ),
            )
        )

    diagnostics = ProfileDiagnostics(
        q_eff_profile_gap_ratio=(
            _profile_gap_ratio(evaluations, "q_eff_per_month")
            if support.q_eff_supported
            else None
        ),
        response_gain_profile_gap_ratio=(
            _profile_gap_ratio(evaluations, "response_gain_mm_per_month")
            if support.xi_supported
            else None
        ),
    )
    identifiability = identifiability_warnings(support, diagnostics)
    if not admissible_members:
        return _blocked_result(
            regime=regime,
            support=support,
            population=population,
            visits=ordered_visits,
            identifiability=identifiability,
            provenance_warnings=provenance_warnings,
            blocked_reasons=("empty_feasible_set_under_objective_gap_ratio",),
        )

    admissible = tuple(
        sorted(
            admissible_members,
            key=lambda item: (
                item.objective_value,
                item.child.mu0_mm_per_month,
                item.child.q_eff_per_month,
                item.child.response_gain_mm_per_month,
            ),
        )
    )
    feasible_boxes = build_feasible_boxes(
        admissible_children=tuple(admissible_children),
        support=support,
        box=layer.child_parameter_box,
        profile_diagnostics=diagnostics,
        objective_gap_ratio=objective_gap_ratio,
        contraction_threshold_ratio=contraction_threshold_ratio,
        min_profile_gap_ratio=min_profile_gap_ratio,
    )

    snapshot = FitQualitySnapshot(
        observation_mae_al_mm=best.mae_al_mm,
        observation_mae_se_D=best.mae_se_D,
        objective_value=best.objective_value,
        profile_diagnostics=diagnostics,
    )
    reasons = set(low_confidence_reasons(support, snapshot))
    reasons.difference_update(identifiability)
    reasons.update(provenance_warnings)
    if (
        support.q_eff_supported
        and feasible_boxes.q_eff_per_month is not None
        and feasible_boxes.q_eff_per_month.width > 0.0
    ):
        reasons.add("set_valued_q_eff_interval_nontrivial")
    if (
        support.xi_supported
        and feasible_boxes.response_gain_mm_per_month is not None
        and feasible_boxes.response_gain_mm_per_month.width > 0.0
    ):
        reasons.add("set_valued_response_gain_interval_nontrivial")

    decision = decide_fit_support_status(
        support=support,
        feasible_boxes=feasible_boxes,
        low_confidence_reasons=tuple(sorted(reasons)),
        provenance_warnings=provenance_warnings,
    )
    reported_low_confidence = tuple(
        sorted(reasons.union(identifiability).union(decision.reasons))
    )
    fitted_params = None
    forecast = None
    if feasible_boxes.profile_class == "contracted_point":
        fitted_params = _fitted_params_for_best(
            regime=regime,
            support=support,
            baseline_visit=ordered_visits[0],
            population=population,
            best_child=best.child,
        )
        forecast = admissible[0].forecast_12_24_36m

    return SetValuedFitResult(
        regime=regime,
        support=support,
        support_status=decision.status,
        population=population,
        best_child=best.child,
        best_last_state=best.states[-1],
        best_objective_value=best.objective_value,
        admissible_theta=feasible_boxes,
        feasible_boxes=feasible_boxes,
        admissible_members=admissible,
        fitted_params=fitted_params,
        identifiability_warnings=identifiability,
        provenance_warnings=provenance_warnings,
        low_confidence_reasons=reported_low_confidence,
        last_visit_age_years=ordered_visits[-1].age_years,
        last_visit_keratometry_D=_keratometry_for_visit(ordered_visits[-1], population),
        profile_diagnostics=diagnostics,
        forecast_12_24_36m=forecast,
    )


def fit_admissible_set(**kwargs) -> SetValuedFitResult:
    return fit_feasible_set(**kwargs)
