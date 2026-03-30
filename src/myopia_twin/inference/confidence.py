from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from myopia_twin.domain.types import TreatmentClass
from myopia_twin.model.minimal import PopulationParams
from myopia_twin.synthetic.cohort import treatment_to_control_vector

RegimeCD = Literal["C", "D"]


@dataclass(frozen=True)
class FitSupport:
    regime: RegimeCD
    visit_count: int
    q_eff_supported: bool
    xi_supported: bool
    treatment_variation_informative: bool
    adherence_informative: bool
    has_orthokeratology: bool


@dataclass(frozen=True)
class ProfileDiagnostics:
    q_eff_profile_gap_ratio: float | None = None
    response_gain_profile_gap_ratio: float | None = None


@dataclass(frozen=True)
class FitQualitySnapshot:
    observation_mae_al_mm: float
    observation_mae_se_D: float
    objective_value: float
    profile_diagnostics: ProfileDiagnostics


def _dot(a: tuple[float, ...], b: tuple[float, ...]) -> float:
    return sum(x * y for x, y in zip(a, b))


def _structural_exposure(
    treatment_class: TreatmentClass,
    adherence_effective: float,
    population: PopulationParams,
) -> float:
    control = treatment_to_control_vector(treatment_class, adherence_effective)
    return _dot(population.beta_C_signature, control.as_tuple())


def determine_fit_support(
    regime: RegimeCD,
    visits: tuple[object, ...],
    population: PopulationParams,
) -> FitSupport:
    if regime not in {"C", "D"}:
        raise ValueError("determine_fit_support only supports regimes C and D")
    visit_count = len(visits)
    q_eff_supported = visit_count >= 3
    has_orthokeratology = any(
        getattr(visit, "treatment_class", "observation") == "orthokeratology"
        for visit in visits
    )
    if regime == "C":
        return FitSupport(
            regime=regime,
            visit_count=visit_count,
            q_eff_supported=q_eff_supported,
            xi_supported=False,
            treatment_variation_informative=False,
            adherence_informative=False,
            has_orthokeratology=has_orthokeratology,
        )

    treatment_classes = [getattr(visit, "treatment_class", "observation") for visit in visits]
    adherence_values = [getattr(visit, "adherence_effective", None) for visit in visits]
    adherence_informative = all(
        value is not None or treatment_class == "observation"
        for value, treatment_class in zip(adherence_values, treatment_classes)
    )
    exposures: list[float] = []
    for treatment_class, adherence_value in zip(treatment_classes, adherence_values):
        effective_adherence = adherence_value if adherence_value is not None else 1.0
        exposures.append(
            _structural_exposure(
                treatment_class=treatment_class,
                adherence_effective=effective_adherence,
                population=population,
            )
        )
    rounded = {round(value, 12) for value in exposures}
    treatment_variation_informative = len(rounded) > 1 and any(abs(value) > 1e-12 for value in exposures)
    xi_supported = q_eff_supported and adherence_informative and treatment_variation_informative
    return FitSupport(
        regime=regime,
        visit_count=visit_count,
        q_eff_supported=q_eff_supported,
        xi_supported=xi_supported,
        treatment_variation_informative=treatment_variation_informative,
        adherence_informative=adherence_informative,
        has_orthokeratology=has_orthokeratology,
    )


def identifiability_warnings(
    support: FitSupport,
    diagnostics: ProfileDiagnostics,
) -> tuple[str, ...]:
    warnings: list[str] = []
    if not support.q_eff_supported:
        warnings.append("q_eff_not_supported_by_visit_count")
    if support.regime == "D" and not support.treatment_variation_informative:
        warnings.append("xi_not_supported_without_treatment_variation")
    if support.regime == "D" and not support.adherence_informative:
        warnings.append("xi_not_supported_without_informative_adherence")
    if diagnostics.q_eff_profile_gap_ratio is not None and diagnostics.q_eff_profile_gap_ratio < 0.05:
        warnings.append("flat_profile_q_eff")
    if (
        diagnostics.response_gain_profile_gap_ratio is not None
        and diagnostics.response_gain_profile_gap_ratio < 0.05
    ):
        warnings.append("flat_profile_xi")
    return tuple(sorted(set(warnings)))


def low_confidence_reasons(
    support: FitSupport,
    fit_quality: FitQualitySnapshot,
) -> tuple[str, ...]:
    reasons: list[str] = []
    if not support.q_eff_supported:
        reasons.extend(
            [
                "fewer_than_3_visits_for_q_eff",
                "q_eff_fixed_to_nominal_prior",
            ]
        )
    if support.regime == "D" and not support.treatment_variation_informative:
        reasons.append("xi_fixed_due_to_uninformative_treatment")
    if support.regime == "D" and not support.adherence_informative:
        reasons.append("adherence_not_informative")
    if support.regime == "D" and support.has_orthokeratology and not support.xi_supported:
        reasons.append("orthokeratology_with_fixed_response_gain")
    if fit_quality.observation_mae_al_mm > 0.05:
        reasons.append("high_al_observation_error")
    if fit_quality.observation_mae_se_D > 0.50:
        reasons.append("high_se_observation_error")
    reasons.extend(identifiability_warnings(support, fit_quality.profile_diagnostics))
    return tuple(sorted(set(reasons)))
