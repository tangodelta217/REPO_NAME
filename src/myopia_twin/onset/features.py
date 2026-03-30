from __future__ import annotations

from dataclasses import dataclass
from datetime import date

from myopia_twin.domain.types import EyeLabel
from myopia_twin.io.patient_loader import NormalizedEyeVisit, NormalizedPatientRecord
from myopia_twin.model.minimal import emmetropic_axial_length, emmetropic_se_reference_D
from myopia_twin.population.frozen import nominal_population_params_v1

_PROVENANCE_WARNING_FLAGS = {
    "mixed_device_session",
    "software_changed_since_previous_visit",
    "device_harmonization_required",
    "device_metadata_incomplete",
    "software_version_missing",
    "measurement_order_missing",
    "time_of_day_missing",
    "operator_metadata_missing",
}
_ORTHO_K_BLOCKING_FLAGS = {
    "washout_incomplete",
    "ortho_k_optical_contamination",
}


def _round_float(value: float | None) -> float | None:
    if value is None:
        return None
    return round(value, 6)


@dataclass(frozen=True)
class OnsetFeatureVector:
    patient_id: str
    eye: EyeLabel
    evaluated_visit_index: int
    evaluated_visit_date: date
    age_years: float | None
    current_cycloplegic_refraction_D: float
    current_axial_length_mm: float | None
    emmetropic_reference_se_D: float | None
    emmetropic_reference_axial_length_mm: float | None
    refractive_deviation_from_reference_D: float | None
    axial_length_excess_mm: float | None
    prior_visit_index: int | None
    prior_visit_date: date | None
    prior_age_years: float | None
    prior_axial_length_mm: float | None
    prior_axial_length_change_mm: float | None
    prior_reference_axial_change_mm: float | None
    prior_axial_length_change_excess_mm: float | None
    prior_interval_months: float | None
    refraction_class: str
    cycloplegia_status: str
    current_or_recent_ortho_k: bool
    mixed_device_with_previous_visits: bool
    software_changed_since_previous_visit: bool
    current_quality_flags: tuple[str, ...]
    prior_quality_flags: tuple[str, ...]
    missingness_warnings: tuple[str, ...]
    provenance_warnings: tuple[str, ...]

    @property
    def canonical_cycloplegic_refraction(self) -> bool:
        return self.refraction_class == "canonical" and self.cycloplegia_status == "complete"

    @property
    def orthokeratology_observation_blocked(self) -> bool:
        current_flags = set(self.current_quality_flags)
        return bool(_ORTHO_K_BLOCKING_FLAGS.intersection(current_flags))

    @property
    def prior_axial_change_available(self) -> bool:
        return (
            self.prior_axial_length_change_mm is not None
            and self.prior_reference_axial_change_mm is not None
            and self.prior_axial_length_change_excess_mm is not None
        )

    @property
    def same_device_preferred(self) -> bool:
        return not self.mixed_device_with_previous_visits and not self.software_changed_since_previous_visit

    def to_json_dict(self) -> dict[str, object]:
        return {
            "age_years": _round_float(self.age_years),
            "axial_length_excess_mm": _round_float(self.axial_length_excess_mm),
            "canonical_cycloplegic_refraction": self.canonical_cycloplegic_refraction,
            "current_axial_length_mm": _round_float(self.current_axial_length_mm),
            "current_cycloplegic_refraction_D": _round_float(self.current_cycloplegic_refraction_D),
            "current_or_recent_ortho_k": self.current_or_recent_ortho_k,
            "current_quality_flags": list(self.current_quality_flags),
            "cycloplegia_status": self.cycloplegia_status,
            "emmetropic_reference_axial_length_mm": _round_float(self.emmetropic_reference_axial_length_mm),
            "emmetropic_reference_se_D": _round_float(self.emmetropic_reference_se_D),
            "evaluated_visit_date": self.evaluated_visit_date.isoformat(),
            "evaluated_visit_index": self.evaluated_visit_index,
            "eye": self.eye,
            "missingness_warnings": list(self.missingness_warnings),
            "orthokeratology_observation_blocked": self.orthokeratology_observation_blocked,
            "patient_id": self.patient_id,
            "prior_age_years": _round_float(self.prior_age_years),
            "prior_axial_length_change_excess_mm": _round_float(self.prior_axial_length_change_excess_mm),
            "prior_axial_length_change_mm": _round_float(self.prior_axial_length_change_mm),
            "prior_axial_length_mm": _round_float(self.prior_axial_length_mm),
            "prior_interval_months": _round_float(self.prior_interval_months),
            "prior_quality_flags": list(self.prior_quality_flags),
            "prior_reference_axial_change_mm": _round_float(self.prior_reference_axial_change_mm),
            "prior_visit_date": (
                None if self.prior_visit_date is None else self.prior_visit_date.isoformat()
            ),
            "prior_visit_index": self.prior_visit_index,
            "provenance_warnings": list(self.provenance_warnings),
            "refractive_deviation_from_reference_D": _round_float(self.refractive_deviation_from_reference_D),
            "refraction_class": self.refraction_class,
            "same_device_preferred": self.same_device_preferred,
            "software_changed_since_previous_visit": self.software_changed_since_previous_visit,
        }


def _select_current_visit(
    history: tuple[NormalizedEyeVisit, ...],
    visit_index: int | None,
) -> NormalizedEyeVisit:
    if not history:
        raise ValueError("onset module requires at least one eye visit")
    if visit_index is None:
        return history[-1]
    for item in history:
        if item.visit_index == visit_index:
            return item
    raise ValueError(f"eye history does not contain visit_index={visit_index}")


def _select_prior_axial_visit(
    history: tuple[NormalizedEyeVisit, ...],
    current_visit_index: int,
) -> NormalizedEyeVisit | None:
    for item in reversed(history):
        if item.visit_index >= current_visit_index:
            continue
        if item.axial_length_mm is None:
            continue
        return item
    return None


def _prior_interval_months(
    current: NormalizedEyeVisit,
    previous: NormalizedEyeVisit | None,
) -> float | None:
    if previous is None:
        return None
    return current.months_from_baseline - previous.months_from_baseline


def build_onset_feature_vector(
    record: NormalizedPatientRecord,
    eye: EyeLabel,
    *,
    visit_index: int | None = None,
) -> OnsetFeatureVector:
    history = record.eye_history(eye)
    current = _select_current_visit(history, visit_index)
    previous = _select_prior_axial_visit(history, current.visit_index)

    population = nominal_population_params_v1()
    reference = population.reference

    missingness_warnings: list[str] = []
    provenance_warnings: set[str] = set()

    age_years = current.age_years
    current_axial_length_mm = current.axial_length_mm

    if age_years is None:
        missingness_warnings.append("age_years_unavailable")
    if current_axial_length_mm is None:
        missingness_warnings.append("current_axial_length_unavailable")

    emmetropic_reference_se_D = None
    emmetropic_reference_axial_length_mm = None
    refractive_deviation_from_reference_D = None
    axial_length_excess_mm = None
    if age_years is not None:
        emmetropic_reference_se_D = emmetropic_se_reference_D(age_years, reference)
        emmetropic_reference_axial_length_mm = emmetropic_axial_length(age_years, reference)
        refractive_deviation_from_reference_D = (
            current.spherical_equivalent_cycloplegic_D - emmetropic_reference_se_D
        )
        if current_axial_length_mm is not None:
            axial_length_excess_mm = current_axial_length_mm - emmetropic_reference_axial_length_mm

    prior_age_years = None if previous is None else previous.age_years
    prior_axial_length_mm = None if previous is None else previous.axial_length_mm
    prior_axial_length_change_mm = None
    prior_reference_axial_change_mm = None
    prior_axial_length_change_excess_mm = None
    if previous is None:
        missingness_warnings.append("prior_axial_length_change_unavailable")
    elif (
        current_axial_length_mm is None
        or prior_axial_length_mm is None
        or age_years is None
        or prior_age_years is None
    ):
        missingness_warnings.append("prior_axial_length_change_unavailable")
    else:
        prior_axial_length_change_mm = current_axial_length_mm - prior_axial_length_mm
        prior_reference_axial_change_mm = emmetropic_axial_length(age_years, reference) - emmetropic_axial_length(
            prior_age_years,
            reference,
        )
        prior_axial_length_change_excess_mm = (
            prior_axial_length_change_mm - prior_reference_axial_change_mm
        )

    current_quality_flags = tuple(sorted(current.observational_metadata.derived_quality_flags))
    prior_quality_flags = (
        ()
        if previous is None
        else tuple(sorted(previous.observational_metadata.derived_quality_flags))
    )
    provenance_warnings.update(
        flag
        for flag in current_quality_flags + prior_quality_flags
        if flag in _PROVENANCE_WARNING_FLAGS
    )

    return OnsetFeatureVector(
        patient_id=record.patient_id,
        eye=eye,
        evaluated_visit_index=current.visit_index,
        evaluated_visit_date=current.visit_date,
        age_years=age_years,
        current_cycloplegic_refraction_D=current.spherical_equivalent_cycloplegic_D,
        current_axial_length_mm=current_axial_length_mm,
        emmetropic_reference_se_D=emmetropic_reference_se_D,
        emmetropic_reference_axial_length_mm=emmetropic_reference_axial_length_mm,
        refractive_deviation_from_reference_D=refractive_deviation_from_reference_D,
        axial_length_excess_mm=axial_length_excess_mm,
        prior_visit_index=(None if previous is None else previous.visit_index),
        prior_visit_date=(None if previous is None else previous.visit_date),
        prior_age_years=prior_age_years,
        prior_axial_length_mm=prior_axial_length_mm,
        prior_axial_length_change_mm=prior_axial_length_change_mm,
        prior_reference_axial_change_mm=prior_reference_axial_change_mm,
        prior_axial_length_change_excess_mm=prior_axial_length_change_excess_mm,
        prior_interval_months=_prior_interval_months(current, previous),
        refraction_class=current.observational_metadata.refraction_context.refraction_class,
        cycloplegia_status=current.observational_metadata.refraction_context.cycloplegia_status,
        current_or_recent_ortho_k=current.observational_metadata.ortho_k_status.current_or_recent_use,
        mixed_device_with_previous_visits=(
            current.observational_metadata.device_session_context.mixed_device_with_previous_visits
        ),
        software_changed_since_previous_visit=(
            current.observational_metadata.device_session_context.software_changed_since_previous_visit
        ),
        current_quality_flags=current_quality_flags,
        prior_quality_flags=prior_quality_flags,
        missingness_warnings=tuple(sorted(set(missingness_warnings))),
        provenance_warnings=tuple(sorted(provenance_warnings)),
    )
