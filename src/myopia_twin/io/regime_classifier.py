from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from myopia_twin.domain.types import EyeLabel
from myopia_twin.inference.confidence import FitSupport, determine_fit_support
from myopia_twin.io.patient_loader import NormalizedEyeVisit, NormalizedPatientRecord, build_constrained_fit_visits
from myopia_twin.io.qc_rules import longitudinal_blocking_confidence_flags, longitudinal_warning_confidence_flags
from myopia_twin.model.symbols import assimilated_interval_months
from myopia_twin.population.frozen import nominal_population_params_v1

Regime = Literal["A", "B", "C", "D"]

_OBSERVATIONAL_BLOCKER_PRIORITY = (
    "cycloplegia_incomplete",
    "noncanonical_refraction",
    "washout_incomplete",
    "ortho_k_optical_contamination",
    "device_role_coverage_incomplete",
    "mixed_device_without_harmonization",
    "device_metadata_incomplete",
    "software_version_missing",
    "measurement_order_missing",
    "time_of_day_missing",
    "operator_metadata_missing",
)


@dataclass(frozen=True)
class EyeRegimeClassification:
    eye: EyeLabel
    regime: Regime
    visit_count: int
    supported_for_individual_fit: bool
    unsupported_reason: str | None
    inferable_parameters: tuple[str, ...]
    confidence_flags: tuple[str, ...]
    fit_support_preview: FitSupport | None

    def to_json_dict(self) -> dict[str, object]:
        return {
            "confidence_flags": list(self.confidence_flags),
            "eye": self.eye,
            "fit_support_preview": (
                None
                if self.fit_support_preview is None
                else {
                    "adherence_informative": self.fit_support_preview.adherence_informative,
                    "has_orthokeratology": self.fit_support_preview.has_orthokeratology,
                    "q_eff_supported": self.fit_support_preview.q_eff_supported,
                    "regime": self.fit_support_preview.regime,
                    "treatment_variation_informative": self.fit_support_preview.treatment_variation_informative,
                    "visit_count": self.fit_support_preview.visit_count,
                    "xi_supported": self.fit_support_preview.xi_supported,
                }
            ),
            "inferable_parameters": list(self.inferable_parameters),
            "regime": self.regime,
            "supported_for_individual_fit": self.supported_for_individual_fit,
            "unsupported_reason": self.unsupported_reason,
            "visit_count": self.visit_count,
        }


@dataclass(frozen=True)
class PatientRegimeClassification:
    patient_id: str
    eyes: tuple[EyeRegimeClassification, ...]
    confidence_flags: tuple[str, ...]

    def to_json_dict(self) -> dict[str, object]:
        return {
            "confidence_flags": list(self.confidence_flags),
            "eyes": [item.to_json_dict() for item in self.eyes],
            "patient_id": self.patient_id,
        }


def _has_monthly_spacing(history: tuple[NormalizedEyeVisit, ...]) -> bool:
    for current, nxt in zip(history, history[1:]):
        if current.age_years is None or nxt.age_years is None:
            return False
        months_delta = assimilated_interval_months(current.age_years, nxt.age_years)
        if months_delta < 1:
            return False
    return True


def _inferable_parameters(regime: Regime, support: FitSupport | None) -> tuple[str, ...]:
    if regime == "A":
        return ("refractive_offset_composite",)
    if regime == "B":
        return ("refractive_offset_composite", "non_axial_disambiguation")
    if regime == "C":
        parameters = ["axial_length_mm_0", "non_axial_offset_D_0", "net_drive_surrogate"]
        if support is not None and support.q_eff_supported:
            parameters.append("q_eff_per_month")
        return tuple(parameters)
    parameters = ["axial_length_mm_0", "non_axial_offset_D_0", "net_drive_surrogate"]
    if support is not None and support.q_eff_supported:
        parameters.append("q_eff_per_month")
    if support is not None and support.xi_supported:
        parameters.append("response_gain_mm_per_month")
    return tuple(parameters)


def _observational_confidence_flags(history: tuple[NormalizedEyeVisit, ...]) -> tuple[str, ...]:
    flags: set[str] = set()
    for visit in history:
        flags.update(visit.observational_metadata.normalization_flags)
        flags.update(
            longitudinal_warning_confidence_flags(
                derived_flags=visit.observational_metadata.derived_quality_flags,
            )
        )
        flags.update(
            longitudinal_blocking_confidence_flags(
                derived_flags=visit.observational_metadata.derived_quality_flags,
                devices=visit.observational_metadata.device_metadata_qc_payload(),
            )
        )
    return tuple(sorted(flags))


def _first_observational_blocker(history: tuple[NormalizedEyeVisit, ...]) -> str | None:
    blockers: set[str] = set()
    for visit in history:
        blockers.update(
            longitudinal_blocking_confidence_flags(
                derived_flags=visit.observational_metadata.derived_quality_flags,
                devices=visit.observational_metadata.device_metadata_qc_payload(),
            )
        )
    for code in _OBSERVATIONAL_BLOCKER_PRIORITY:
        if code in blockers:
            return code
    return None


def _classify_eye_history(history: tuple[NormalizedEyeVisit, ...]) -> EyeRegimeClassification:
    if not history:
        raise ValueError("cannot classify an empty eye history")
    has_axial_all = all(item.axial_length_mm is not None for item in history)
    has_axial_any = any(item.axial_length_mm is not None for item in history)
    has_keratometry_all = all(item.keratometry_D is not None for item in history)
    has_keratometry_any = any(item.keratometry_D is not None for item in history)
    has_treatment_history_all = all(item.treatment.recorded for item in history)
    has_treatment_history_any = any(item.treatment.recorded for item in history)
    age_available = all(item.age_years is not None for item in history)
    confidence_flags: list[str] = list(_observational_confidence_flags(history))

    if has_axial_any and not has_axial_all:
        confidence_flags.append("partial_axial_length_coverage")
    if has_keratometry_any and not has_keratometry_all:
        confidence_flags.append("partial_keratometry_coverage")
    if has_treatment_history_any and not has_treatment_history_all:
        confidence_flags.append("partial_treatment_history")
    if not age_available:
        confidence_flags.append("age_unavailable_without_date_of_birth")
    if any(item.treatment.treatment_class == "unknown" for item in history):
        confidence_flags.append("unknown_treatment_class")
    if any(item.treatment.adherence_effective is None and item.treatment.treatment_class != "observation" for item in history):
        confidence_flags.append("uninformative_adherence")
    if any(
        item.treatment.treatment_class == "orthokeratology"
        or item.observational_metadata.ortho_k_status.current_or_recent_use
        for item in history
    ):
        confidence_flags.append("orthokeratology_present")

    if has_axial_all:
        regime: Regime = "D" if has_treatment_history_all else "C"
    elif has_keratometry_all:
        regime = "B"
    else:
        regime = "A"

    unsupported_reason: str | None = None
    fit_support_preview: FitSupport | None = None
    supported_for_individual_fit = False
    if regime == "A":
        unsupported_reason = "regime_a_refraction_only"
    elif regime == "B":
        unsupported_reason = "regime_b_without_axial_length"
    elif not age_available:
        unsupported_reason = "age_unavailable_without_date_of_birth"
    else:
        observational_blocker = _first_observational_blocker(history)
        if observational_blocker is not None:
            unsupported_reason = observational_blocker
        elif not _has_monthly_spacing(history):
            confidence_flags.append("visit_spacing_below_one_month")
            unsupported_reason = "visit_spacing_below_one_month"
        else:
            fit_support_preview = determine_fit_support(
                regime=regime,
                visits=build_constrained_fit_visits_from_history(history),
                population=nominal_population_params_v1(),
            )
            supported_for_individual_fit = True
            if not fit_support_preview.q_eff_supported:
                confidence_flags.append("q_eff_not_supported_by_visit_count")
            if regime == "D" and not fit_support_preview.treatment_variation_informative:
                confidence_flags.append("xi_not_supported_without_treatment_variation")
            if regime == "D" and not fit_support_preview.adherence_informative:
                confidence_flags.append("xi_not_supported_without_informative_adherence")

    return EyeRegimeClassification(
        eye=history[0].eye,
        regime=regime,
        visit_count=len(history),
        supported_for_individual_fit=supported_for_individual_fit,
        unsupported_reason=unsupported_reason,
        inferable_parameters=_inferable_parameters(regime, fit_support_preview),
        confidence_flags=tuple(sorted(set(confidence_flags))),
        fit_support_preview=fit_support_preview,
    )


def build_constrained_fit_visits_from_history(
    history: tuple[NormalizedEyeVisit, ...],
) -> tuple[object, ...]:
    return tuple(item.to_constrained_fit_visit() for item in history)


def classify_patient_regimes(record: NormalizedPatientRecord) -> PatientRegimeClassification:
    eyes = tuple(_classify_eye_history(record.eye_history(eye)) for eye in record.available_eyes)
    flags = sorted(set(record.normalization_flags).union(*(set(item.confidence_flags) for item in eyes)))
    return PatientRegimeClassification(
        patient_id=record.patient_id,
        eyes=eyes,
        confidence_flags=tuple(flags),
    )
