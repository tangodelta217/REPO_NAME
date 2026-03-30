from __future__ import annotations

from dataclasses import dataclass
from math import inf
from statistics import fmean
from typing import Literal

from myopia_twin.domain.types import TreatmentClass
from myopia_twin.inference.abstention import FitSupportStatus, decide_fit_support_status
from myopia_twin.inference.confidence import (
    FitQualitySnapshot,
    FitSupport,
    ProfileDiagnostics,
    determine_fit_support,
    identifiability_warnings,
    low_confidence_reasons,
)
from myopia_twin.inference.profile_boxes import FeasibleBoxes, build_feasible_boxes
from myopia_twin.model.minimal import (
    ChildParameterBox,
    ChildParams,
    ControlVector,
    MinimalState,
    PopulationParams,
    canonical_step,
    emmetropic_growth_mm_per_month,
    excess_drive_mm_per_month,
    initialize_state,
    observe_spherical_equivalent,
    structural_velocity_mm_per_month,
)
from myopia_twin.observation import (
    ObservationOperatorResult,
    ObservationProvenance,
    ProvenanceAwareObservationOperator,
    observation_low_confidence_reasons,
)
from myopia_twin.model.symbols import (
    horizon_month_start_ages,
    interval_month_start_ages,
)
from myopia_twin.ortho_k import evaluate_ortho_k_policy, resolve_structural_fit_keratometry_D
from myopia_twin.population.frozen import nominal_child_params_v1
from myopia_twin.synthetic.cohort import population_with_beta_c_library, treatment_to_control_vector

RegimeCD = Literal["C", "D"]


@dataclass(frozen=True)
class ConstrainedFitVisit:
    age_years: float
    axial_length_mm: float
    spherical_equivalent_D: float
    keratometry_D: float | None = None
    treatment_class: TreatmentClass = "observation"
    adherence_effective: float | None = None
    observation_provenance: ObservationProvenance | None = None


@dataclass(frozen=True)
class FittedParams:
    axial_length_mm_0: float
    non_axial_offset_D_0: float
    mu0_mm_per_month: float
    q_eff_per_month: float
    response_gain_mm_per_month: float
    drive_parameter_kind: str
    q_eff_estimated: bool
    response_gain_estimated: bool


@dataclass(frozen=True)
class FitQuality:
    objective_value: float
    observation_mae_al_mm: float
    observation_mae_se_D: float
    q_eff_profile_gap_ratio: float | None
    response_gain_profile_gap_ratio: float | None


@dataclass(frozen=True)
class ForecastPoint:
    horizon_months: int
    axial_length_mm: float
    spherical_equivalent_D: float


@dataclass(frozen=True)
class ForecastBundle:
    month_12: ForecastPoint
    month_24: ForecastPoint
    month_36: ForecastPoint


@dataclass(frozen=True)
class ConstrainedFitResult:
    regime: RegimeCD
    support_status: FitSupportStatus
    fitted_params: FittedParams
    fit_quality: FitQuality
    feasible_boxes: FeasibleBoxes
    identifiability_warnings: tuple[str, ...]
    provenance_warnings: tuple[str, ...]
    low_confidence_reasons: tuple[str, ...]
    forecast_12_24_36m: ForecastBundle

    @property
    def forecasts_12_24_36m(self) -> ForecastBundle:
        return self.forecast_12_24_36m


@dataclass(frozen=True)
class _CandidateEvaluation:
    child: ChildParams
    states: tuple[MinimalState, ...]
    objective_value: float
    mae_al_mm: float
    mae_se_D: float


def _huber(z_score: float, delta: float) -> float:
    abs_value = abs(z_score)
    if abs_value <= delta:
        return 0.5 * z_score * z_score
    return delta * (abs_value - 0.5 * delta)


def _control_for_visit(
    visit: ConstrainedFitVisit,
    regime: RegimeCD,
    support: FitSupport,
) -> ControlVector:
    if regime == "C":
        return ControlVector()
    adherence = visit.adherence_effective
    if adherence is None:
        adherence = 1.0
    if not support.adherence_informative and visit.treatment_class != "observation":
        adherence = 1.0
    return treatment_to_control_vector(visit.treatment_class, adherence)


def _keratometry_for_visit(visit: ConstrainedFitVisit, population: PopulationParams) -> float:
    provenance = visit.observation_provenance
    policy = evaluate_ortho_k_policy(
        current_or_recent_use=(
            provenance.orthokeratology_current_or_recent if provenance is not None else False
        ),
        orthokeratology_on_treatment=(
            provenance.orthokeratology_on_treatment if provenance is not None else False
        ),
        washout_status=(
            provenance.washout_status if provenance is not None else "not_applicable"
        ),
        washout_hours=(
            provenance.washout_hours if provenance is not None else None
        ),
        optical_contamination_status=(
            provenance.optical_contamination_status if provenance is not None else "none"
        ),
    )
    return resolve_structural_fit_keratometry_D(
        observed_keratometry_D=visit.keratometry_D,
        reference_keratometry_D=population.reference.keratometry_reference_D,
        policy=policy,
    )


def _rollout_candidate(
    visits: tuple[ConstrainedFitVisit, ...],
    regime: RegimeCD,
    child: ChildParams,
    population: PopulationParams,
    support: FitSupport,
) -> tuple[MinimalState, ...] | None:
    baseline = visits[0]
    baseline_control = _control_for_visit(baseline, regime, support)
    state = initialize_state(
        age_years=baseline.age_years,
        spherical_equivalent_D=baseline.spherical_equivalent_D,
        baseline_axial_length_mm=baseline.axial_length_mm,
        keratometry_D=_keratometry_for_visit(baseline, population),
        child=child,
        population=population,
        control=baseline_control,
    )
    states = [state]
    for current_visit, next_visit in zip(visits, visits[1:]):
        control = _control_for_visit(current_visit, regime, support)
        keratometry_D = _keratometry_for_visit(current_visit, population)
        step_ages = interval_month_start_ages(current_visit.age_years, next_visit.age_years)
        if len(step_ages) < 1:
            return None
        next_state = state
        for step_age_years in step_ages:
            structural_velocity = structural_velocity_mm_per_month(
                state=next_state,
                age_years=step_age_years,
                child=child,
                population=population,
            )
            if structural_velocity < -1e-12:
                return None
            next_state = canonical_step(
                state=next_state,
                control=control,
                age_years=step_age_years,
                keratometry_D=keratometry_D,
                child=child,
                population=population,
            )
        state = next_state
        states.append(state)
    return tuple(states)


def _evaluate_candidate(
    visits: tuple[ConstrainedFitVisit, ...],
    regime: RegimeCD,
    child: ChildParams,
    population: PopulationParams,
    support: FitSupport,
    sigma_axial_length_mm: float,
    sigma_spherical_equivalent_D: float,
    huber_delta: float,
) -> _CandidateEvaluation | None:
    states = _rollout_candidate(
        visits=visits,
        regime=regime,
        child=child,
        population=population,
        support=support,
    )
    if states is None:
        return None
    al_residuals: list[float] = []
    se_residuals: list[float] = []
    objective_value = 0.0
    for visit, state in zip(visits, states):
        observed = _observation_result_for_visit(
            visit=visit,
            state=state,
            population=population,
        )
        if observed is not None and observed.axial_length_mm is None:
            return None
        predicted_al, predicted_se = _predicted_channels_from_result(
            observation_result=observed,
            state=state,
            population=population,
        )
        if predicted_al is not None:
            al_sigma = sigma_axial_length_mm
            if observed is not None and observed.axial_length.residual_tolerance.nominal_sigma is not None:
                al_sigma = observed.axial_length.residual_tolerance.nominal_sigma
            al_error = predicted_al - visit.axial_length_mm
            al_residuals.append(abs(al_error))
            objective_value += _huber(al_error / al_sigma, delta=huber_delta)
        if predicted_se is not None:
            se_sigma = sigma_spherical_equivalent_D
            if observed is not None and observed.spherical_equivalent.residual_tolerance.nominal_sigma is not None:
                se_sigma = observed.spherical_equivalent.residual_tolerance.nominal_sigma
            se_error = predicted_se - visit.spherical_equivalent_D
            se_residuals.append(abs(se_error))
            objective_value += _huber(se_error / se_sigma, delta=huber_delta)
    if not al_residuals:
        return None
    return _CandidateEvaluation(
        child=child,
        states=states,
        objective_value=objective_value,
        mae_al_mm=fmean(al_residuals) if al_residuals else 0.0,
        mae_se_D=fmean(se_residuals) if se_residuals else 0.0,
    )


def _observation_result_for_visit(
    *,
    visit: ConstrainedFitVisit,
    state: MinimalState,
    population: PopulationParams,
) -> ObservationOperatorResult | None:
    if visit.observation_provenance is None:
        return None
    return ProvenanceAwareObservationOperator(visit.observation_provenance)(
        state,
        population,
        keratometry_D=visit.keratometry_D,
    )


def _predicted_channels_from_result(
    *,
    observation_result: ObservationOperatorResult | None,
    state: MinimalState,
    population: PopulationParams,
) -> tuple[float | None, float | None]:
    if observation_result is None:
        return state.axial_length_mm, observe_spherical_equivalent(state, population)
    return observation_result.axial_length_mm, observation_result.spherical_equivalent_D


def _visit_provenance_reasons(visits: tuple[ConstrainedFitVisit, ...]) -> tuple[str, ...]:
    reasons: set[str] = set()
    for visit in visits:
        if visit.observation_provenance is None:
            continue
        reasons.update(observation_low_confidence_reasons(visit.observation_provenance))
    return tuple(sorted(reasons))


def _axis(lower: float, upper: float, count: int) -> tuple[float, ...]:
    if count <= 1 or lower == upper:
        return (lower,)
    return tuple(lower + (upper - lower) * index / (count - 1) for index in range(count))


def _refined_bounds(center: float, lower: float, upper: float, coarse_axis: tuple[float, ...]) -> tuple[float, float]:
    if len(coarse_axis) < 2:
        return lower, upper
    step = coarse_axis[1] - coarse_axis[0]
    return max(lower, center - step), min(upper, center + step)


def _candidate_children(
    nominal_child: ChildParams,
    box: ChildParameterBox,
    support: FitSupport,
    coarse_points: int,
) -> tuple[ChildParams, ...]:
    mu_axis = _axis(box.mu0_min_mm_per_month, box.mu0_max_mm_per_month, coarse_points)
    q_axis = (
        _axis(box.q_eff_min_per_month, box.q_eff_max_per_month, coarse_points)
        if support.q_eff_supported
        else (nominal_child.q_eff_per_month,)
    )
    if support.regime == "C":
        xi_axis = (0.0,)
    elif support.xi_supported:
        xi_axis = _axis(
            box.response_gain_min_mm_per_month,
            box.response_gain_max_mm_per_month,
            coarse_points,
        )
    else:
        xi_axis = (nominal_child.response_gain_mm_per_month,)
    return tuple(
        ChildParams(
            mu0_mm_per_month=mu_value,
            q_eff_per_month=q_value,
            response_gain_mm_per_month=xi_value,
            age0_years=nominal_child.age0_years,
        )
        for mu_value in mu_axis
        for q_value in q_axis
        for xi_value in xi_axis
    )


def _refined_children(
    best_child: ChildParams,
    nominal_child: ChildParams,
    box: ChildParameterBox,
    support: FitSupport,
    coarse_points: int,
    refine_points: int,
) -> tuple[ChildParams, ...]:
    mu_coarse = _axis(box.mu0_min_mm_per_month, box.mu0_max_mm_per_month, coarse_points)
    mu_bounds = _refined_bounds(best_child.mu0_mm_per_month, box.mu0_min_mm_per_month, box.mu0_max_mm_per_month, mu_coarse)
    mu_axis = _axis(mu_bounds[0], mu_bounds[1], refine_points)

    if support.q_eff_supported:
        q_coarse = _axis(box.q_eff_min_per_month, box.q_eff_max_per_month, coarse_points)
        q_bounds = _refined_bounds(best_child.q_eff_per_month, box.q_eff_min_per_month, box.q_eff_max_per_month, q_coarse)
        q_axis = _axis(q_bounds[0], q_bounds[1], refine_points)
    else:
        q_axis = (nominal_child.q_eff_per_month,)

    if support.regime == "C":
        xi_axis = (0.0,)
    elif support.xi_supported:
        xi_coarse = _axis(
            box.response_gain_min_mm_per_month,
            box.response_gain_max_mm_per_month,
            coarse_points,
        )
        xi_bounds = _refined_bounds(
            best_child.response_gain_mm_per_month,
            box.response_gain_min_mm_per_month,
            box.response_gain_max_mm_per_month,
            xi_coarse,
        )
        xi_axis = _axis(xi_bounds[0], xi_bounds[1], refine_points)
    else:
        xi_axis = (nominal_child.response_gain_mm_per_month,)

    children: list[ChildParams] = []
    for mu_value in mu_axis:
        for q_value in q_axis:
            for xi_value in xi_axis:
                children.append(
                    ChildParams(
                        mu0_mm_per_month=mu_value,
                        q_eff_per_month=q_value,
                        response_gain_mm_per_month=xi_value,
                        age0_years=nominal_child.age0_years,
                    )
                )
    return tuple(children)


def _search_best_candidate(
    visits: tuple[ConstrainedFitVisit, ...],
    regime: RegimeCD,
    population: PopulationParams,
    support: FitSupport,
    box: ChildParameterBox,
    sigma_axial_length_mm: float,
    sigma_spherical_equivalent_D: float,
    huber_delta: float,
    coarse_points: int,
    refine_points: int,
) -> tuple[_CandidateEvaluation, tuple[_CandidateEvaluation, ...]]:
    nominal_child = nominal_child_params_v1(age0_years=visits[0].age_years)
    coarse_evaluations: list[_CandidateEvaluation] = []
    for child in _candidate_children(nominal_child, box, support, coarse_points):
        evaluation = _evaluate_candidate(
            visits=visits,
            regime=regime,
            child=child,
            population=population,
            support=support,
            sigma_axial_length_mm=sigma_axial_length_mm,
            sigma_spherical_equivalent_D=sigma_spherical_equivalent_D,
            huber_delta=huber_delta,
        )
        if evaluation is not None:
            coarse_evaluations.append(evaluation)
    if not coarse_evaluations:
        raise ValueError("no valid candidate satisfies the hard physiological constraints")
    best_coarse = min(coarse_evaluations, key=lambda item: item.objective_value)

    refined_evaluations: list[_CandidateEvaluation] = []
    for child in _refined_children(
        best_child=best_coarse.child,
        nominal_child=nominal_child,
        box=box,
        support=support,
        coarse_points=coarse_points,
        refine_points=refine_points,
    ):
        evaluation = _evaluate_candidate(
            visits=visits,
            regime=regime,
            child=child,
            population=population,
            support=support,
            sigma_axial_length_mm=sigma_axial_length_mm,
            sigma_spherical_equivalent_D=sigma_spherical_equivalent_D,
            huber_delta=huber_delta,
        )
        if evaluation is not None:
            refined_evaluations.append(evaluation)
    all_evaluations = tuple(coarse_evaluations + refined_evaluations)
    best = min(all_evaluations, key=lambda item: item.objective_value)
    return best, all_evaluations


def _profile_gap_ratio(
    evaluations: tuple[_CandidateEvaluation, ...],
    parameter_name: str,
) -> float | None:
    if not evaluations:
        return None
    best = min(evaluations, key=lambda item: item.objective_value)
    best_loss = best.objective_value
    best_value = getattr(best.child, parameter_name)
    alternatives = [
        item.objective_value
        for item in evaluations
        if abs(getattr(item.child, parameter_name) - best_value) > 1e-12
    ]
    if not alternatives:
        return None
    gap = min(alternatives) - best_loss
    return gap / max(1.0, best_loss)


def _forecast_bundle(
    last_state: MinimalState,
    last_visit: ConstrainedFitVisit,
    child: ChildParams,
    population: PopulationParams,
    regime: RegimeCD,
    support: FitSupport,
) -> ForecastBundle:
    current_control = _control_for_visit(last_visit, regime, support)
    keratometry_D = _keratometry_for_visit(last_visit, population)
    state = last_state
    checkpoints: dict[int, ForecastPoint] = {}
    for horizon, current_age_years in enumerate(
        horizon_month_start_ages(last_visit.age_years, 36),
        start=1,
    ):
        state = canonical_step(
            state=state,
            control=current_control,
            age_years=current_age_years,
            keratometry_D=keratometry_D,
            child=child,
            population=population,
        )
        if horizon in {12, 24, 36}:
            checkpoints[horizon] = ForecastPoint(
                horizon_months=horizon,
                axial_length_mm=state.axial_length_mm,
                spherical_equivalent_D=observe_spherical_equivalent(state, population),
            )
    return ForecastBundle(
        month_12=checkpoints[12],
        month_24=checkpoints[24],
        month_36=checkpoints[36],
    )


def fit_constrained_eye(
    regime: RegimeCD,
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
) -> ConstrainedFitResult:
    if regime not in {"C", "D"}:
        raise ValueError("fit_constrained_eye only supports regimes C and D")
    if len(visits) < 1:
        raise ValueError("at least one visit is required")
    ordered_visits = tuple(sorted(visits, key=lambda item: item.age_years))
    if any((visit.axial_length_mm is None) for visit in ordered_visits):
        raise ValueError("regimes C and D require axial length in every visit")

    layer, population = population_with_beta_c_library(beta_c_library_key)
    support = determine_fit_support(regime, ordered_visits, population)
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

    diagnostics = ProfileDiagnostics(
        q_eff_profile_gap_ratio=_profile_gap_ratio(evaluations, "q_eff_per_month") if support.q_eff_supported else None,
        response_gain_profile_gap_ratio=(
            _profile_gap_ratio(evaluations, "response_gain_mm_per_month") if support.xi_supported else None
        ),
    )
    fit_quality = FitQuality(
        objective_value=best.objective_value,
        observation_mae_al_mm=best.mae_al_mm,
        observation_mae_se_D=best.mae_se_D,
        q_eff_profile_gap_ratio=diagnostics.q_eff_profile_gap_ratio,
        response_gain_profile_gap_ratio=diagnostics.response_gain_profile_gap_ratio,
    )
    snapshot = FitQualitySnapshot(
        observation_mae_al_mm=fit_quality.observation_mae_al_mm,
        observation_mae_se_D=fit_quality.observation_mae_se_D,
        objective_value=fit_quality.objective_value,
        profile_diagnostics=diagnostics,
    )
    warnings = identifiability_warnings(support, diagnostics)
    provenance_warnings = _visit_provenance_reasons(ordered_visits)
    admissible_children = tuple(
        evaluation.child
        for evaluation in evaluations
        if ((evaluation.objective_value - best.objective_value) / max(1.0, best.objective_value))
        <= objective_gap_ratio + 1e-12
    )
    feasible_boxes = build_feasible_boxes(
        admissible_children=admissible_children,
        support=support,
        box=layer.child_parameter_box,
        profile_diagnostics=diagnostics,
        objective_gap_ratio=objective_gap_ratio,
        contraction_threshold_ratio=contraction_threshold_ratio,
        min_profile_gap_ratio=min_profile_gap_ratio,
    )
    base_low_confidence = set(low_confidence_reasons(support, snapshot))
    base_low_confidence.difference_update(warnings)
    low_confidence = tuple(sorted(base_low_confidence.union(provenance_warnings)))
    decision = decide_fit_support_status(
        support=support,
        feasible_boxes=feasible_boxes,
        low_confidence_reasons=low_confidence,
        provenance_warnings=provenance_warnings,
    )
    reported_low_confidence = tuple(
        sorted(set(low_confidence).union(warnings).union(decision.reasons))
    )

    baseline = ordered_visits[0]
    fitted_params = FittedParams(
        axial_length_mm_0=baseline.axial_length_mm,
        non_axial_offset_D_0=baseline.spherical_equivalent_D + population.gamma_L_D_per_mm * baseline.axial_length_mm,
        mu0_mm_per_month=best.child.mu0_mm_per_month,
        q_eff_per_month=best.child.q_eff_per_month,
        response_gain_mm_per_month=best.child.response_gain_mm_per_month,
        drive_parameter_kind=(
            "mu0_restricted"
            if regime == "C" or support.xi_supported
            else "net_drive_surrogate"
        ),
        q_eff_estimated=support.q_eff_supported,
        response_gain_estimated=support.xi_supported,
    )
    forecasts = _forecast_bundle(
        last_state=best.states[-1],
        last_visit=ordered_visits[-1],
        child=best.child,
        population=population,
        regime=regime,
        support=support,
    )
    return ConstrainedFitResult(
        regime=regime,
        support_status=decision.status,
        fitted_params=fitted_params,
        fit_quality=fit_quality,
        feasible_boxes=feasible_boxes,
        identifiability_warnings=warnings,
        provenance_warnings=provenance_warnings,
        low_confidence_reasons=reported_low_confidence,
        forecast_12_24_36m=forecasts,
    )
