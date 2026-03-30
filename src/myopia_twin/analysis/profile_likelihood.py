from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from myopia_twin.inference.confidence import FitSupport, determine_fit_support
from myopia_twin.inference.constrained_fit import (
    ConstrainedFitVisit,
    _forecast_bundle,
    _search_best_candidate,
)
from myopia_twin.synthetic.cohort import population_with_beta_c_library

ProfileClassification = Literal["bounded", "one_sided_flat", "broadly_flat"]


@dataclass(frozen=True)
class ProfileSearchSettings:
    beta_c_library_key: str = "class_agnostic_default"
    sigma_axial_length_mm: float = 0.05
    sigma_spherical_equivalent_D: float = 0.50
    huber_delta: float = 1.5
    coarse_grid_points: int = 9
    refine_grid_points: int = 7
    flat_gap_ratio: float = 0.05

    def to_json_dict(self) -> dict[str, object]:
        return {
            "beta_c_library_key": self.beta_c_library_key,
            "coarse_grid_points": self.coarse_grid_points,
            "flat_gap_ratio": self.flat_gap_ratio,
            "huber_delta": self.huber_delta,
            "refine_grid_points": self.refine_grid_points,
            "sigma_axial_length_mm": self.sigma_axial_length_mm,
            "sigma_spherical_equivalent_D": self.sigma_spherical_equivalent_D,
        }


@dataclass(frozen=True)
class ProfileEvaluation:
    mu0_mm_per_month: float
    q_eff_per_month: float
    response_gain_mm_per_month: float
    objective_value: float
    al_forecast_mm_by_horizon: dict[int, float]


@dataclass(frozen=True)
class ParameterProfile:
    parameter_name: str
    best_value: float
    best_objective: float
    lower_gap_ratio: float | None
    upper_gap_ratio: float | None
    classification: ProfileClassification
    evaluated_point_count: int

    def to_row(self) -> dict[str, object]:
        return {
            "best_objective": round(self.best_objective, 6),
            "best_value": round(self.best_value, 6),
            "classification": self.classification,
            "evaluated_point_count": self.evaluated_point_count,
            "lower_gap_ratio": None if self.lower_gap_ratio is None else round(self.lower_gap_ratio, 6),
            "parameter_name": self.parameter_name,
            "upper_gap_ratio": None if self.upper_gap_ratio is None else round(self.upper_gap_ratio, 6),
        }


@dataclass(frozen=True)
class ProfileSearchResult:
    regime: str
    support: FitSupport
    evaluations: tuple[ProfileEvaluation, ...]
    best_objective: float
    flat_gap_ratio: float


def classify_profile_shape(
    lower_gap_ratio: float | None,
    upper_gap_ratio: float | None,
    *,
    flat_gap_ratio: float = 0.05,
) -> ProfileClassification:
    lower_flat = lower_gap_ratio is None or lower_gap_ratio < flat_gap_ratio
    upper_flat = upper_gap_ratio is None or upper_gap_ratio < flat_gap_ratio
    if lower_flat and upper_flat:
        return "broadly_flat"
    if lower_flat or upper_flat:
        return "one_sided_flat"
    return "bounded"


def build_profile_search_result(
    *,
    regime: str,
    visits: tuple[ConstrainedFitVisit, ...],
    settings: ProfileSearchSettings,
) -> ProfileSearchResult:
    if regime not in {"C", "D"}:
        raise ValueError("profile likelihood is only supported for regimes C and D")

    ordered_visits = tuple(sorted(visits, key=lambda item: item.age_years))
    layer, population = population_with_beta_c_library(settings.beta_c_library_key)
    support = determine_fit_support(regime, ordered_visits, population)
    best, evaluations = _search_best_candidate(
        visits=ordered_visits,
        regime=regime,
        population=population,
        support=support,
        box=layer.child_parameter_box,
        sigma_axial_length_mm=settings.sigma_axial_length_mm,
        sigma_spherical_equivalent_D=settings.sigma_spherical_equivalent_D,
        huber_delta=settings.huber_delta,
        coarse_points=settings.coarse_grid_points,
        refine_points=settings.refine_grid_points,
    )
    samples: list[ProfileEvaluation] = []
    for evaluation in evaluations:
        forecast = _forecast_bundle(
            last_state=evaluation.states[-1],
            last_visit=ordered_visits[-1],
            child=evaluation.child,
            population=population,
            regime=regime,
            support=support,
        )
        samples.append(
            ProfileEvaluation(
                mu0_mm_per_month=evaluation.child.mu0_mm_per_month,
                q_eff_per_month=evaluation.child.q_eff_per_month,
                response_gain_mm_per_month=evaluation.child.response_gain_mm_per_month,
                objective_value=evaluation.objective_value,
                al_forecast_mm_by_horizon={
                    12: forecast.month_12.axial_length_mm,
                    24: forecast.month_24.axial_length_mm,
                    36: forecast.month_36.axial_length_mm,
                },
            )
        )
    return ProfileSearchResult(
        regime=regime,
        support=support,
        evaluations=tuple(samples),
        best_objective=best.objective_value,
        flat_gap_ratio=settings.flat_gap_ratio,
    )


def _profile_gap_ratios(
    evaluations: tuple[ProfileEvaluation, ...],
    *,
    parameter_name: str,
    best_objective: float,
) -> tuple[float, float | None, float | None, int]:
    grouped: dict[float, float] = {}
    for evaluation in evaluations:
        parameter_value = getattr(evaluation, parameter_name)
        current = grouped.get(parameter_value)
        if current is None or evaluation.objective_value < current:
            grouped[parameter_value] = evaluation.objective_value
    ordered = sorted(grouped.items())
    best_value, _ = min(ordered, key=lambda item: item[1])
    scale = max(1.0, best_objective)
    lower_gaps = [(objective - best_objective) / scale for value, objective in ordered if value < best_value]
    upper_gaps = [(objective - best_objective) / scale for value, objective in ordered if value > best_value]
    return best_value, (min(lower_gaps) if lower_gaps else None), (min(upper_gaps) if upper_gaps else None), len(ordered)


def profile_supported_parameters(
    *,
    regime: str,
    visits: tuple[ConstrainedFitVisit, ...],
    settings: ProfileSearchSettings,
) -> tuple[ParameterProfile, ...]:
    search = build_profile_search_result(regime=regime, visits=visits, settings=settings)
    parameter_names = ["mu0_mm_per_month"]
    if search.support.q_eff_supported:
        parameter_names.append("q_eff_per_month")
    if search.support.xi_supported:
        parameter_names.append("response_gain_mm_per_month")

    profiles: list[ParameterProfile] = []
    for parameter_name in parameter_names:
        best_value, lower_gap, upper_gap, point_count = _profile_gap_ratios(
            search.evaluations,
            parameter_name=parameter_name,
            best_objective=search.best_objective,
        )
        profiles.append(
            ParameterProfile(
                parameter_name=parameter_name,
                best_value=best_value,
                best_objective=search.best_objective,
                lower_gap_ratio=lower_gap,
                upper_gap_ratio=upper_gap,
                classification=classify_profile_shape(
                    lower_gap,
                    upper_gap,
                    flat_gap_ratio=search.flat_gap_ratio,
                ),
                evaluated_point_count=point_count,
            )
        )
    return tuple(profiles)
