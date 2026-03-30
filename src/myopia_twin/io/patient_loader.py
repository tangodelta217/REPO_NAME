from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Any, Literal

from myopia_twin.control.exposure import build_exposure_step, treatment_to_control_vector
from myopia_twin.domain.types import EyeLabel, PatientProfile, TreatmentClass, TreatmentStatus, VisitEyeMeasurement
from myopia_twin.inference.constrained_fit import ConstrainedFitVisit
from myopia_twin.io.patient_schema import assert_patient_payload_valid, load_patient_payload
from myopia_twin.io.qc_rules import derive_observational_quality_flags
from myopia_twin.observation import (
    ObservationDeviceMetadata,
    ObservationProvenance,
    ObservationSessionMetadata,
)

AdherenceBand = Literal["low", "medium", "high", "unknown"] | None
AdherenceSource = (
    Literal[
        "parent_report",
        "self_report",
        "clinician_estimate",
        "device_log",
        "bottle_count",
        "pharmacy_record",
        "site_crf",
        "unknown",
        "not_applicable",
    ]
    | None
)
AdherenceSourceInstrument = (
    Literal[
        "structured_interview",
        "questionnaire",
        "device_export",
        "bottle_count_sheet",
        "pharmacy_record",
        "site_crf",
        "clinician_note",
        "unknown",
        "not_applicable",
    ]
    | None
)
Sex = Literal["female", "male", "other", "unknown"]
RefractionClass = Literal["canonical", "noncanonical"]
CycloplegiaStatus = Literal["complete", "partial", "none", "unknown"]
CycloplegiaExceptionStatus = Literal["not_applicable", "documented_exception", "unknown"]
CycloplegiaExceptionReason = (
    Literal["contraindicated", "declined", "logistics_unavailable", "protocol_deviation", "unknown"] | None
)
CanonicalDeviationReason = (
    Literal[
        "no_cycloplegia",
        "partial_cycloplegia",
        "post_ortho_k_without_washout",
        "mixed_device_session",
        "software_changed_since_previous_visit",
        "time_of_day_missing",
        "measurement_order_missing",
        "operator_missing",
        "protocol_deviation",
        "unknown",
    ]
    | None
)
DeviceRole = Literal["axial_length", "refraction", "keratometry"]
HarmonizationStatus = Literal[
    "canonical_same_stack",
    "harmonized_cross_stack",
    "mixed_unharmonized",
    "unknown",
]
WashoutStatus = Literal["not_applicable", "complete", "incomplete", "unknown"]
OpticalContaminationStatus = Literal["none", "possible", "present", "unknown"]
AdverseEventContextStatus = Literal["none_reported", "reported_in_sidecar", "not_captured", "unknown"]

_EYE_ORDER = {"OD": 0, "OS": 1}
_ADHERENCE_EFFECTIVE = {
    "low": 0.33,
    "medium": 0.66,
    "high": 1.0,
}

_TREATMENT_MODALITY_FOR_PROVENANCE = {
    "atropine": "atropine",
    "myopia_control_spectacles": "spectacles",
    "multifocal_soft_cl": "soft_contact",
    "orthokeratology": "orthokeratology",
}


def _parse_date(value: str | None) -> date | None:
    if value is None:
        return None
    return date.fromisoformat(value)


def _round_float(value: float | None) -> float | None:
    if value is None:
        return None
    return round(value, 6)


def _normalized_optional_text(value: object) -> str | None:
    if value is None:
        return None
    if not isinstance(value, str):
        raise TypeError("environment passthrough fields must be strings or null")
    text = value.strip()
    return text or None


def _age_years(date_of_birth: date | None, visit_date: date) -> float | None:
    if date_of_birth is None:
        return None
    age_days = (visit_date - date_of_birth).days
    if age_days < 0:
        raise ValueError("visit_date cannot precede date_of_birth")
    return age_days / 365.2425


def _months_from_baseline(baseline_date: date, visit_date: date) -> float:
    return ((visit_date - baseline_date).days / 365.2425) * 12.0


def _treatment_modality_for_provenance(treatment_class: TreatmentClass) -> str | None:
    return _TREATMENT_MODALITY_FOR_PROVENANCE.get(treatment_class)


@dataclass(frozen=True)
class NormalizedTreatment:
    recorded: bool
    treatment_class: TreatmentClass
    start_date: date | None
    atropine_concentration_percent: float | None
    adherence_band: AdherenceBand
    source_of_adherence: AdherenceSource
    adherence_source_instrument: AdherenceSourceInstrument
    adherence_effective: float | None
    confidence_flags: tuple[str, ...]

    def to_json_dict(self) -> dict[str, object]:
        return {
            "adherence_band": self.adherence_band,
            "adherence_source_instrument": self.adherence_source_instrument,
            "adherence_effective": _round_float(self.adherence_effective),
            "atropine_concentration_percent": self.atropine_concentration_percent,
            "confidence_flags": list(self.confidence_flags),
            "recorded": self.recorded,
            "source_of_adherence": self.source_of_adherence,
            "start_date": self.start_date.isoformat() if self.start_date is not None else None,
            "treatment_class": self.treatment_class,
        }

    def to_treatment_status(self) -> TreatmentStatus:
        return TreatmentStatus(
            treatment_class=self.treatment_class,
            atropine_concentration_percent=self.atropine_concentration_percent,
            adherence_band=self.adherence_band or "unknown",
        )


@dataclass(frozen=True)
class NormalizedEyeMeasurement:
    eye: EyeLabel
    source_eye_index: int
    spherical_equivalent_cycloplegic_D: float
    axial_length_mm: float | None
    cycloplegia_flag: bool | None
    keratometry_D: float | None

    def to_json_dict(self) -> dict[str, object]:
        return {
            "axial_length_mm": self.axial_length_mm,
            "cycloplegia_flag": self.cycloplegia_flag,
            "eye": self.eye,
            "keratometry_D": self.keratometry_D,
            "source_eye_index": self.source_eye_index,
            "spherical_equivalent_cycloplegic_D": self.spherical_equivalent_cycloplegic_D,
        }

    def to_visit_eye_measurement(self) -> VisitEyeMeasurement:
        return VisitEyeMeasurement(
            eye=self.eye,
            spherical_equivalent_cycloplegic_D=self.spherical_equivalent_cycloplegic_D,
            axial_length_mm=self.axial_length_mm,
            cycloplegia_flag=self.cycloplegia_flag,
            keratometry_D=self.keratometry_D,
        )

    def to_qc_dict(self) -> dict[str, object]:
        return {
            "axial_length_mm": self.axial_length_mm,
            "eye": self.eye,
            "keratometry_D": self.keratometry_D,
            "spherical_equivalent_D": self.spherical_equivalent_cycloplegic_D,
        }


@dataclass(frozen=True)
class NormalizedRefractionContext:
    refraction_class: RefractionClass
    cycloplegia_status: CycloplegiaStatus
    canonical_deviation_reason: CanonicalDeviationReason
    cycloplegia_exception: "NormalizedCycloplegiaException"

    def to_json_dict(self) -> dict[str, object]:
        return {
            "canonical_deviation_reason": self.canonical_deviation_reason,
            "cycloplegia_status": self.cycloplegia_status,
            "cycloplegia_exception": self.cycloplegia_exception.to_json_dict(),
            "refraction_class": self.refraction_class,
        }


@dataclass(frozen=True)
class NormalizedCycloplegiaException:
    status: CycloplegiaExceptionStatus
    reason_code: CycloplegiaExceptionReason
    note_deidentified: str | None

    def to_json_dict(self) -> dict[str, object]:
        return {
            "note_deidentified": self.note_deidentified,
            "reason_code": self.reason_code,
            "status": self.status,
        }


@dataclass(frozen=True)
class NormalizedDeviceSessionContext:
    mixed_device_with_previous_visits: bool
    software_changed_since_previous_visit: bool

    def to_json_dict(self) -> dict[str, object]:
        return {
            "mixed_device_with_previous_visits": self.mixed_device_with_previous_visits,
            "software_changed_since_previous_visit": self.software_changed_since_previous_visit,
        }


@dataclass(frozen=True)
class NormalizedDeviceMetadataEntry:
    device_role: DeviceRole
    manufacturer: str
    model: str
    software_version: str
    site_device_id: str
    operator_code: str
    measurement_order: int
    time_of_day_local: str
    harmonization_status: HarmonizationStatus
    same_hardware_as_previous_visit: bool | None = None
    same_software_as_previous_visit: bool | None = None
    calibration_date: date | None = None
    serial_hash: str | None = None

    def to_json_dict(self) -> dict[str, object]:
        return {
            "calibration_date": self.calibration_date.isoformat() if self.calibration_date is not None else None,
            "device_role": self.device_role,
            "harmonization_status": self.harmonization_status,
            "manufacturer": self.manufacturer,
            "measurement_order": self.measurement_order,
            "model": self.model,
            "operator_code": self.operator_code,
            "same_hardware_as_previous_visit": self.same_hardware_as_previous_visit,
            "same_software_as_previous_visit": self.same_software_as_previous_visit,
            "serial_hash": self.serial_hash,
            "site_device_id": self.site_device_id,
            "software_version": self.software_version,
            "time_of_day_local": self.time_of_day_local,
        }

    def to_qc_dict(self) -> dict[str, object]:
        return {
            "device_role": self.device_role,
            "harmonization_status": self.harmonization_status,
            "manufacturer": self.manufacturer,
            "measurement_order": self.measurement_order,
            "model": self.model,
            "operator_code": self.operator_code,
            "site_device_id": self.site_device_id,
            "software_version": self.software_version,
            "time_of_day_local": self.time_of_day_local,
        }


@dataclass(frozen=True)
class NormalizedOrthoKStatus:
    current_or_recent_use: bool
    washout_status: WashoutStatus
    washout_hours: float | None
    optical_contamination_status: OpticalContaminationStatus

    def to_json_dict(self) -> dict[str, object]:
        return {
            "current_or_recent_use": self.current_or_recent_use,
            "optical_contamination_status": self.optical_contamination_status,
            "washout_hours": self.washout_hours,
            "washout_status": self.washout_status,
        }


@dataclass(frozen=True)
class NormalizedEnvironmentContext:
    outdoor_time_band: str | None
    near_work_band: str | None
    light_exposure_context: str | None
    school_intensity_proxy: str | None
    normalization_flags: tuple[str, ...]

    def to_json_dict(self) -> dict[str, object]:
        return {
            "light_exposure_context": self.light_exposure_context,
            "near_work_band": self.near_work_band,
            "normalization_flags": list(self.normalization_flags),
            "outdoor_time_band": self.outdoor_time_band,
            "school_intensity_proxy": self.school_intensity_proxy,
        }


@dataclass(frozen=True)
class NormalizedAdverseEventContext:
    status: AdverseEventContextStatus
    event_ids: tuple[str, ...]
    normalization_flags: tuple[str, ...]

    def to_json_dict(self) -> dict[str, object]:
        return {
            "event_ids": list(self.event_ids),
            "normalization_flags": list(self.normalization_flags),
            "status": self.status,
        }


@dataclass(frozen=True)
class NormalizedObservationalMetadata:
    refraction_context: NormalizedRefractionContext
    device_session_context: NormalizedDeviceSessionContext
    device_metadata: tuple[NormalizedDeviceMetadataEntry, ...]
    ortho_k_status: NormalizedOrthoKStatus
    derived_quality_flags: tuple[str, ...]
    normalization_flags: tuple[str, ...]

    def to_json_dict(self) -> dict[str, object]:
        return {
            "derived_quality_flags": list(self.derived_quality_flags),
            "device_metadata": [item.to_json_dict() for item in self.device_metadata],
            "device_session_context": self.device_session_context.to_json_dict(),
            "normalization_flags": list(self.normalization_flags),
            "ortho_k_status": self.ortho_k_status.to_json_dict(),
            "refraction_context": self.refraction_context.to_json_dict(),
        }

    def device_metadata_qc_payload(self) -> tuple[dict[str, object], ...]:
        return tuple(item.to_qc_dict() for item in self.device_metadata)


@dataclass(frozen=True)
class NormalizedVisit:
    visit_index: int
    source_visit_index: int
    visit_date: date
    age_years: float | None
    months_from_baseline: float
    environment_context: NormalizedEnvironmentContext
    treatment: NormalizedTreatment
    eyes: tuple[NormalizedEyeMeasurement, ...]
    adverse_event_context: NormalizedAdverseEventContext
    observational_metadata: NormalizedObservationalMetadata

    def to_json_dict(self) -> dict[str, object]:
        return {
            "adverse_event_context": self.adverse_event_context.to_json_dict(),
            "age_years": _round_float(self.age_years),
            "environment_context": self.environment_context.to_json_dict(),
            "eyes": [item.to_json_dict() for item in self.eyes],
            "months_from_baseline": _round_float(self.months_from_baseline),
            "observational_metadata": self.observational_metadata.to_json_dict(),
            "source_visit_index": self.source_visit_index,
            "treatment": self.treatment.to_json_dict(),
            "visit_date": self.visit_date.isoformat(),
            "visit_index": self.visit_index,
        }


@dataclass(frozen=True)
class NormalizedEyeVisit:
    eye: EyeLabel
    visit_index: int
    source_visit_index: int
    source_eye_index: int
    visit_date: date
    age_years: float | None
    months_from_baseline: float
    spherical_equivalent_cycloplegic_D: float
    axial_length_mm: float | None
    cycloplegia_flag: bool | None
    keratometry_D: float | None
    treatment: NormalizedTreatment
    environment_context: NormalizedEnvironmentContext
    observational_metadata: NormalizedObservationalMetadata

    def to_json_dict(self) -> dict[str, object]:
        return {
            "age_years": _round_float(self.age_years),
            "axial_length_mm": self.axial_length_mm,
            "cycloplegia_flag": self.cycloplegia_flag,
            "eye": self.eye,
            "environment_context": self.environment_context.to_json_dict(),
            "keratometry_D": self.keratometry_D,
            "months_from_baseline": _round_float(self.months_from_baseline),
            "observational_metadata": self.observational_metadata.to_json_dict(),
            "source_eye_index": self.source_eye_index,
            "source_visit_index": self.source_visit_index,
            "spherical_equivalent_cycloplegic_D": self.spherical_equivalent_cycloplegic_D,
            "treatment": self.treatment.to_json_dict(),
            "visit_date": self.visit_date.isoformat(),
            "visit_index": self.visit_index,
        }

    def to_constrained_fit_visit(self, *, include_observation_provenance: bool = False) -> ConstrainedFitVisit:
        if self.age_years is None:
            raise ValueError("cannot build constrained fit visits without age_years")
        if self.axial_length_mm is None:
            raise ValueError("regimes C and D require axial length for every informative visit")
        provenance: ObservationProvenance | None = None
        if include_observation_provenance:
            current_modality = _treatment_modality_for_provenance(self.treatment.treatment_class)
            adherence_known = self.treatment.source_of_adherence not in {None, "unknown"}
            adherence_state = "unknown"
            orthokeratology_on_treatment: bool | None = (
                True if self.treatment.treatment_class == "orthokeratology" else False
            )
            if current_modality is not None:
                control = treatment_to_control_vector(
                    self.treatment.treatment_class,
                    self.treatment.adherence_effective or 0.0,
                    environment_exposure=0.0,
                )
                step = build_exposure_step(
                    control,
                    modality=current_modality,
                    adherence_known=adherence_known,
                )
                adherence_state = "unknown" if not adherence_known else step.adherence_state
                if current_modality == "orthokeratology":
                    orthokeratology_on_treatment = True
            device_entries = tuple(
                ObservationDeviceMetadata(
                    device_role=item.device_role,
                    manufacturer=item.manufacturer,
                    model=item.model,
                    software_version=item.software_version,
                    site_device_id=item.site_device_id,
                    operator_code=item.operator_code,
                    measurement_order=item.measurement_order,
                    time_of_day_local=item.time_of_day_local,
                    harmonization_status=item.harmonization_status,
                    same_hardware_as_previous_visit=item.same_hardware_as_previous_visit,
                    same_software_as_previous_visit=item.same_software_as_previous_visit,
                    calibration_date=(
                        item.calibration_date.isoformat()
                        if item.calibration_date is not None
                        else None
                    ),
                    serial_hash=item.serial_hash,
                )
                for item in self.observational_metadata.device_metadata
            )
            provenance = ObservationProvenance(
                protocol_id=(
                    "canonical_protocol"
                    if self.observational_metadata.refraction_context.refraction_class == "canonical"
                    else "noncanonical_protocol"
                ),
                refraction_class=self.observational_metadata.refraction_context.refraction_class,
                cycloplegia_status=self.observational_metadata.refraction_context.cycloplegia_status,
                cycloplegia_exception_status=self.observational_metadata.refraction_context.cycloplegia_exception.status,
                cycloplegia_exception_reason_code=self.observational_metadata.refraction_context.cycloplegia_exception.reason_code,
                orthokeratology_current_or_recent=self.observational_metadata.ortho_k_status.current_or_recent_use,
                orthokeratology_on_treatment=orthokeratology_on_treatment,
                washout_status=self.observational_metadata.ortho_k_status.washout_status,
                washout_hours=self.observational_metadata.ortho_k_status.washout_hours,
                optical_contamination_status=self.observational_metadata.ortho_k_status.optical_contamination_status,
                adherence_state=adherence_state,
                source_of_adherence=self.treatment.source_of_adherence,
                adherence_source_instrument=self.treatment.adherence_source_instrument,
                session_metadata=ObservationSessionMetadata(
                    mixed_device_with_previous_visits=self.observational_metadata.device_session_context.mixed_device_with_previous_visits,
                    software_changed_since_previous_visit=self.observational_metadata.device_session_context.software_changed_since_previous_visit,
                ),
                device_metadata=device_entries,
                spherical_equivalent_observable=True,
                keratometry_observable=self.keratometry_D is not None,
            )
        return ConstrainedFitVisit(
            age_years=self.age_years,
            axial_length_mm=self.axial_length_mm,
            spherical_equivalent_D=self.spherical_equivalent_cycloplegic_D,
            keratometry_D=self.keratometry_D,
            treatment_class=self.treatment.treatment_class,
            adherence_effective=self.treatment.adherence_effective,
            observation_provenance=provenance,
        )


@dataclass(frozen=True)
class NormalizedPatientRecord:
    patient_id: str
    date_of_birth: date | None
    sex: Sex
    ethnicity_bucket: str | None
    parental_myopia_count: int
    visits: tuple[NormalizedVisit, ...]
    available_eyes: tuple[EyeLabel, ...]
    normalization_flags: tuple[str, ...]
    source_path: str | None = None

    def eye_history(self, eye: EyeLabel) -> tuple[NormalizedEyeVisit, ...]:
        snapshots: list[NormalizedEyeVisit] = []
        for visit in self.visits:
            for measurement in visit.eyes:
                if measurement.eye != eye:
                    continue
                snapshots.append(
                    NormalizedEyeVisit(
                        eye=measurement.eye,
                        visit_index=visit.visit_index,
                        source_visit_index=visit.source_visit_index,
                        source_eye_index=measurement.source_eye_index,
                        visit_date=visit.visit_date,
                        age_years=visit.age_years,
                        months_from_baseline=visit.months_from_baseline,
                        spherical_equivalent_cycloplegic_D=measurement.spherical_equivalent_cycloplegic_D,
                        axial_length_mm=measurement.axial_length_mm,
                        cycloplegia_flag=measurement.cycloplegia_flag,
                        keratometry_D=measurement.keratometry_D,
                        treatment=visit.treatment,
                        environment_context=visit.environment_context,
                        observational_metadata=visit.observational_metadata,
                    )
                )
        return tuple(snapshots)

    def baseline_profile(self) -> PatientProfile | None:
        if not self.visits or self.visits[0].age_years is None:
            return None
        return PatientProfile(
            patient_id=self.patient_id,
            sex=self.sex,
            age_years=self.visits[0].age_years,
            parental_myopia_count=self.parental_myopia_count,
            ethnicity_bucket=self.ethnicity_bucket,
        )

    def to_json_dict(self) -> dict[str, object]:
        return {
            "available_eyes": list(self.available_eyes),
            "date_of_birth": self.date_of_birth.isoformat() if self.date_of_birth is not None else None,
            "ethnicity_bucket": self.ethnicity_bucket,
            "normalization_flags": list(self.normalization_flags),
            "parental_myopia_count": self.parental_myopia_count,
            "patient_id": self.patient_id,
            "sex": self.sex,
            "source_path": self.source_path,
            "visits": [item.to_json_dict() for item in self.visits],
        }


def _normalize_treatment(raw_treatment: dict[str, Any] | None, visit_date: date) -> NormalizedTreatment:
    if raw_treatment is None:
        return NormalizedTreatment(
            recorded=False,
            treatment_class="observation",
            start_date=None,
            atropine_concentration_percent=None,
            adherence_band=None,
            source_of_adherence="not_applicable",
            adherence_source_instrument="not_applicable",
            adherence_effective=None,
            confidence_flags=("implicit_observation_for_missing_treatment",),
        )

    treatment_class = raw_treatment["class"]
    adherence_band = raw_treatment.get("adherence_band")
    source_of_adherence = raw_treatment.get("source_of_adherence")
    adherence_source_instrument = raw_treatment.get("adherence_source_instrument")
    start_date = _parse_date(raw_treatment.get("start_date"))
    flags: list[str] = []
    adherence_effective: float | None = None
    if treatment_class == "unknown":
        flags.append("unknown_treatment_class")
    if treatment_class != "observation":
        if adherence_band in _ADHERENCE_EFFECTIVE:
            adherence_effective = _ADHERENCE_EFFECTIVE[adherence_band]
            flags.append("band_mapped_adherence_effective")
        elif adherence_band in {None, "unknown"}:
            flags.append("adherence_not_informative")
    if adherence_band == "unknown":
        flags.append("unknown_adherence_band")
    if start_date is not None and start_date > visit_date:
        flags.append("treatment_start_after_visit")
    return NormalizedTreatment(
        recorded=True,
        treatment_class=treatment_class,
        start_date=start_date,
        atropine_concentration_percent=raw_treatment.get("atropine_concentration_percent"),
        adherence_band=adherence_band,
        source_of_adherence=source_of_adherence,
        adherence_source_instrument=adherence_source_instrument,
        adherence_effective=adherence_effective,
        confidence_flags=tuple(sorted(set(flags))),
    )


def _normalize_eyes(raw_eyes: list[dict[str, Any]]) -> tuple[NormalizedEyeMeasurement, ...]:
    seen: set[EyeLabel] = set()
    normalized: list[NormalizedEyeMeasurement] = []
    for source_eye_index, raw_eye in enumerate(raw_eyes):
        eye = raw_eye["eye"]
        if eye in seen:
            raise ValueError(f"duplicate eye entry '{eye}' within one visit")
        seen.add(eye)
        normalized.append(
            NormalizedEyeMeasurement(
                eye=eye,
                source_eye_index=source_eye_index,
                spherical_equivalent_cycloplegic_D=raw_eye["spherical_equivalent_cycloplegic_D"],
                axial_length_mm=raw_eye.get("axial_length_mm"),
                cycloplegia_flag=raw_eye.get("cycloplegia_flag"),
                keratometry_D=raw_eye.get("keratometry_D"),
            )
        )
    return tuple(sorted(normalized, key=lambda item: _EYE_ORDER[item.eye]))


def _derive_refraction_context_from_eyes(
    eyes: tuple[NormalizedEyeMeasurement, ...],
) -> NormalizedRefractionContext:
    flags = tuple(item.cycloplegia_flag for item in eyes)
    if flags and all(flag is True for flag in flags):
        return NormalizedRefractionContext(
            refraction_class="canonical",
            cycloplegia_status="complete",
            canonical_deviation_reason=None,
            cycloplegia_exception=NormalizedCycloplegiaException(
                status="not_applicable",
                reason_code=None,
                note_deidentified=None,
            ),
        )
    if flags and all(flag is False for flag in flags):
        return NormalizedRefractionContext(
            refraction_class="noncanonical",
            cycloplegia_status="none",
            canonical_deviation_reason="no_cycloplegia",
            cycloplegia_exception=NormalizedCycloplegiaException(
                status="unknown",
                reason_code=None,
                note_deidentified=None,
            ),
        )
    if any(flag is False for flag in flags):
        return NormalizedRefractionContext(
            refraction_class="noncanonical",
            cycloplegia_status="partial",
            canonical_deviation_reason="partial_cycloplegia",
            cycloplegia_exception=NormalizedCycloplegiaException(
                status="unknown",
                reason_code=None,
                note_deidentified=None,
            ),
        )
    if any(flag is None for flag in flags):
        if any(flag is True for flag in flags):
            return NormalizedRefractionContext(
                refraction_class="noncanonical",
                cycloplegia_status="partial",
                canonical_deviation_reason="partial_cycloplegia",
                cycloplegia_exception=NormalizedCycloplegiaException(
                    status="unknown",
                    reason_code=None,
                    note_deidentified=None,
                ),
            )
        return NormalizedRefractionContext(
            refraction_class="noncanonical",
            cycloplegia_status="unknown",
            canonical_deviation_reason="unknown",
            cycloplegia_exception=NormalizedCycloplegiaException(
                status="unknown",
                reason_code=None,
                note_deidentified=None,
            ),
        )
    return NormalizedRefractionContext(
        refraction_class="noncanonical",
        cycloplegia_status="unknown",
        canonical_deviation_reason="unknown",
        cycloplegia_exception=NormalizedCycloplegiaException(
            status="unknown",
            reason_code=None,
            note_deidentified=None,
        ),
    )


def _default_cycloplegia_exception(
    cycloplegia_status: CycloplegiaStatus,
) -> tuple[NormalizedCycloplegiaException, tuple[str, ...]]:
    if cycloplegia_status == "complete":
        return (
            NormalizedCycloplegiaException(
                status="not_applicable",
                reason_code=None,
                note_deidentified=None,
            ),
            (),
        )
    return (
        NormalizedCycloplegiaException(
            status="unknown",
            reason_code=None,
            note_deidentified=None,
        ),
        ("cycloplegia_exception_missing_defaults_applied",),
    )


def _normalize_refraction_context(
    raw_context: dict[str, Any] | None,
    eyes: tuple[NormalizedEyeMeasurement, ...],
) -> tuple[NormalizedRefractionContext, tuple[str, ...]]:
    derived = _derive_refraction_context_from_eyes(eyes)
    if raw_context is None:
        return (
            derived,
            ("refraction_context_derived_from_eye_level_cycloplegia",),
        )

    cycloplegia_exception = raw_context.get("cycloplegia_exception")
    default_exception, default_exception_flags = _default_cycloplegia_exception(
        raw_context["cycloplegia_status"]
    )
    normalized = NormalizedRefractionContext(
        refraction_class=raw_context["refraction_class"],
        cycloplegia_status=raw_context["cycloplegia_status"],
        canonical_deviation_reason=raw_context["canonical_deviation_reason"],
        cycloplegia_exception=(
            NormalizedCycloplegiaException(
                status=cycloplegia_exception["status"],
                reason_code=cycloplegia_exception.get("reason_code"),
                note_deidentified=cycloplegia_exception.get("note_deidentified"),
            )
            if isinstance(cycloplegia_exception, dict)
            else default_exception
        ),
    )
    if derived.cycloplegia_status != "complete" and normalized.cycloplegia_status == "complete":
        return (
            derived,
            ("refraction_context_overridden_by_eye_level_cycloplegia",),
        )
    return (
        normalized,
        default_exception_flags if not isinstance(cycloplegia_exception, dict) else (),
    )


def _normalize_device_session_context(
    raw_context: dict[str, Any] | None,
) -> tuple[NormalizedDeviceSessionContext, tuple[str, ...]]:
    if raw_context is None:
        return (
            NormalizedDeviceSessionContext(
                mixed_device_with_previous_visits=False,
                software_changed_since_previous_visit=False,
            ),
            ("device_session_context_missing_defaults_applied",),
        )
    return (
        NormalizedDeviceSessionContext(
            mixed_device_with_previous_visits=bool(raw_context["mixed_device_with_previous_visits"]),
            software_changed_since_previous_visit=bool(raw_context["software_changed_since_previous_visit"]),
        ),
        (),
    )


def _normalize_device_metadata(
    raw_entries: list[dict[str, Any]] | None,
) -> tuple[tuple[NormalizedDeviceMetadataEntry, ...], tuple[str, ...]]:
    if not raw_entries:
        return (), ("device_metadata_missing",)

    entries = tuple(
        NormalizedDeviceMetadataEntry(
            device_role=entry["device_role"],
            manufacturer=entry["manufacturer"],
            model=entry["model"],
            software_version=entry["software_version"],
            site_device_id=entry["site_device_id"],
            operator_code=entry["operator_code"],
            measurement_order=entry["measurement_order"],
            time_of_day_local=entry["time_of_day_local"],
            harmonization_status=entry["harmonization_status"],
            same_hardware_as_previous_visit=entry.get("same_hardware_as_previous_visit"),
            same_software_as_previous_visit=entry.get("same_software_as_previous_visit"),
            calibration_date=_parse_date(entry.get("calibration_date")),
            serial_hash=entry.get("serial_hash"),
        )
        for entry in raw_entries
    )
    return entries, ()


def _normalize_ortho_k_status(
    raw_status: dict[str, Any] | None,
    treatment_class: TreatmentClass,
) -> tuple[NormalizedOrthoKStatus, tuple[str, ...]]:
    if raw_status is None:
        current_or_recent_use = treatment_class == "orthokeratology"
        default = NormalizedOrthoKStatus(
            current_or_recent_use=current_or_recent_use,
            washout_status=("unknown" if current_or_recent_use else "not_applicable"),
            washout_hours=None,
            optical_contamination_status=("unknown" if current_or_recent_use else "none"),
        )
        return default, ("ortho_k_status_derived_from_treatment_class",)

    return (
        NormalizedOrthoKStatus(
            current_or_recent_use=bool(raw_status["current_or_recent_use"]),
            washout_status=raw_status["washout_status"],
            washout_hours=raw_status.get("washout_hours"),
            optical_contamination_status=raw_status["optical_contamination_status"],
        ),
        (),
    )


def _normalize_environment_context(
    raw_visit: dict[str, Any],
) -> tuple[NormalizedEnvironmentContext, tuple[str, ...]]:
    raw_environment = raw_visit.get("environment_context")
    legacy_outdoor = raw_visit.get("outdoor_hours_per_day_band")
    legacy_near_work = raw_visit.get("nearwork_hours_per_day_band")
    flags: list[str] = []

    if isinstance(raw_environment, dict):
        flags.append("environment_context_context_only_not_therapy")
        if legacy_outdoor is not None or legacy_near_work is not None:
            flags.append("deprecated_environment_alias_fields_present")
            if (
                legacy_outdoor is not None
                and raw_environment.get("outdoor_time_band") not in {None, legacy_outdoor}
            ) or (
                legacy_near_work is not None
                and raw_environment.get("near_work_band") not in {None, legacy_near_work}
            ):
                flags.append("environment_context_canonical_overrides_legacy_aliases")
        environment = NormalizedEnvironmentContext(
            outdoor_time_band=_normalized_optional_text(raw_environment.get("outdoor_time_band")),
            near_work_band=_normalized_optional_text(raw_environment.get("near_work_band")),
            light_exposure_context=_normalized_optional_text(raw_environment.get("light_exposure_context")),
            school_intensity_proxy=_normalized_optional_text(raw_environment.get("school_intensity_proxy")),
            normalization_flags=tuple(sorted(set(flags))),
        )
        return environment, environment.normalization_flags

    if legacy_outdoor is not None or legacy_near_work is not None:
        flags.append("environment_context_context_only_not_therapy")
        flags.append("environment_context_derived_from_deprecated_visit_level_aliases")
        environment = NormalizedEnvironmentContext(
            outdoor_time_band=_normalized_optional_text(legacy_outdoor),
            near_work_band=_normalized_optional_text(legacy_near_work),
            light_exposure_context=None,
            school_intensity_proxy=None,
            normalization_flags=tuple(sorted(set(flags))),
        )
        return environment, environment.normalization_flags

    flags.append("environment_context_context_only_not_therapy")
    flags.append("environment_context_missing_passthrough_defaults")
    environment = NormalizedEnvironmentContext(
        outdoor_time_band=None,
        near_work_band=None,
        light_exposure_context=None,
        school_intensity_proxy=None,
        normalization_flags=tuple(flags),
    )
    return environment, environment.normalization_flags


def _normalize_adverse_event_context(
    raw_context: dict[str, Any] | None,
) -> NormalizedAdverseEventContext:
    if raw_context is None:
        return NormalizedAdverseEventContext(
            status="not_captured",
            event_ids=(),
            normalization_flags=("adverse_event_context_missing_defaults_applied",),
        )
    event_ids = tuple(
        str(item)
        for item in raw_context.get("event_ids", [])
        if isinstance(item, str) and item.strip()
    )
    return NormalizedAdverseEventContext(
        status=raw_context["status"],
        event_ids=event_ids,
        normalization_flags=(),
    )


def _normalize_observational_metadata(
    raw_visit: dict[str, Any],
    eyes: tuple[NormalizedEyeMeasurement, ...],
    treatment: NormalizedTreatment,
) -> NormalizedObservationalMetadata:
    refraction_context, refraction_flags = _normalize_refraction_context(raw_visit.get("refraction_context"), eyes)
    device_session_context, session_flags = _normalize_device_session_context(raw_visit.get("device_session_context"))
    device_metadata, device_flags = _normalize_device_metadata(raw_visit.get("device_metadata"))
    ortho_k_status, ortho_k_flags = _normalize_ortho_k_status(
        raw_visit.get("ortho_k_status"),
        treatment.treatment_class,
    )
    derived_quality_flags = derive_observational_quality_flags(
        refraction_class=refraction_context.refraction_class,
        cycloplegia_status=refraction_context.cycloplegia_status,
        current_or_recent_ortho_k=ortho_k_status.current_or_recent_use,
        washout_status=ortho_k_status.washout_status,
        washout_hours=ortho_k_status.washout_hours,
        optical_contamination_status=ortho_k_status.optical_contamination_status,
        current_treatment_class=treatment.treatment_class,
        mixed_device_with_previous_visits=device_session_context.mixed_device_with_previous_visits,
        software_changed_since_previous_visit=device_session_context.software_changed_since_previous_visit,
        devices=tuple(item.to_qc_dict() for item in device_metadata),
        eyes=tuple(item.to_qc_dict() for item in eyes),
        source_of_adherence=treatment.source_of_adherence,
    )
    normalization_flags = tuple(sorted(set(refraction_flags + session_flags + device_flags + ortho_k_flags)))
    return NormalizedObservationalMetadata(
        refraction_context=refraction_context,
        device_session_context=device_session_context,
        device_metadata=device_metadata,
        ortho_k_status=ortho_k_status,
        derived_quality_flags=derived_quality_flags,
        normalization_flags=normalization_flags,
    )


def normalize_patient_payload(
    payload: dict[str, Any],
    source_path: str | Path | None = None,
) -> NormalizedPatientRecord:
    assert_patient_payload_valid(payload)
    date_of_birth = _parse_date(payload.get("date_of_birth"))

    raw_visits = list(enumerate(payload["visits"]))
    sorted_visits = sorted(
        raw_visits,
        key=lambda item: (_parse_date(item[1]["visit_date"]), item[0]),
    )
    baseline_visit_date = _parse_date(sorted_visits[0][1]["visit_date"])
    assert baseline_visit_date is not None

    normalization_flags: list[str] = []
    if [index for index, _ in sorted_visits] != list(range(len(sorted_visits))):
        normalization_flags.append("visits_reordered_by_date")
    if date_of_birth is None:
        normalization_flags.append("date_of_birth_missing_age_unavailable")

    visits: list[NormalizedVisit] = []
    available_eyes: set[EyeLabel] = set()
    for visit_index, (source_visit_index, raw_visit) in enumerate(sorted_visits):
        visit_date = _parse_date(raw_visit["visit_date"])
        assert visit_date is not None
        age_years = _age_years(date_of_birth, visit_date)
        treatment = _normalize_treatment(raw_visit.get("treatment"), visit_date)
        normalization_flags.extend(treatment.confidence_flags)
        eyes = _normalize_eyes(raw_visit["eyes"])
        environment_context, environment_flags = _normalize_environment_context(raw_visit)
        normalization_flags.extend(environment_flags)
        adverse_event_context = _normalize_adverse_event_context(raw_visit.get("adverse_event_context"))
        normalization_flags.extend(adverse_event_context.normalization_flags)
        observational_metadata = _normalize_observational_metadata(raw_visit, eyes, treatment)
        normalization_flags.extend(observational_metadata.normalization_flags)
        available_eyes.update(item.eye for item in eyes)
        visits.append(
            NormalizedVisit(
                visit_index=visit_index,
                source_visit_index=source_visit_index,
                visit_date=visit_date,
                age_years=age_years,
                months_from_baseline=_months_from_baseline(baseline_visit_date, visit_date),
                environment_context=environment_context,
                treatment=treatment,
                eyes=eyes,
                adverse_event_context=adverse_event_context,
                observational_metadata=observational_metadata,
            )
        )

    return NormalizedPatientRecord(
        patient_id=payload["patient_id"],
        date_of_birth=date_of_birth,
        sex=payload["sex"],
        ethnicity_bucket=payload.get("ethnicity_bucket"),
        parental_myopia_count=payload["parental_myopia_count"],
        visits=tuple(visits),
        available_eyes=tuple(sorted(available_eyes, key=_EYE_ORDER.__getitem__)),
        normalization_flags=tuple(sorted(set(normalization_flags))),
        source_path=(str(source_path) if source_path is not None else None),
    )


def load_patient_record(path: str | Path) -> NormalizedPatientRecord:
    payload = load_patient_payload(path)
    return normalize_patient_payload(payload, source_path=Path(path))


def build_constrained_fit_visits(
    record: NormalizedPatientRecord,
    eye: EyeLabel,
) -> tuple[ConstrainedFitVisit, ...]:
    return tuple(item.to_constrained_fit_visit() for item in record.eye_history(eye))


def build_provenance_aware_constrained_fit_visits(
    record: NormalizedPatientRecord,
    eye: EyeLabel,
) -> tuple[ConstrainedFitVisit, ...]:
    return tuple(
        item.to_constrained_fit_visit(include_observation_provenance=True)
        for item in record.eye_history(eye)
    )
