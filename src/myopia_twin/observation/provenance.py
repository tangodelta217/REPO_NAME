from __future__ import annotations

from dataclasses import dataclass, field
from typing import Literal

from myopia_twin.ortho_k.policy import evaluate_ortho_k_policy

ObservationClass = Literal[
    "AL_CANONICAL_SAME_DEVICE",
    "AL_MIXED_DEVICE",
    "SER_CYCLO_CANONICAL",
    "SER_NONCYCLO",
    "SER_ORTHO_K_CONTAMINATED",
    "K_CANONICAL",
    "K_ORTHO_K_ON_TREATMENT",
    "UNKNOWN_PROVENANCE",
]
ObservationSupportStatus = Literal["supported", "low_confidence", "blocked"]
ObservationChannel = Literal["axial_length", "spherical_equivalent", "keratometry"]
RefractionClass = Literal["canonical", "noncanonical"]
CycloplegiaStatus = Literal["complete", "partial", "none", "unknown"]
CycloplegiaExceptionStatus = Literal["not_applicable", "documented_exception", "unknown"]
WashoutStatus = Literal["not_applicable", "complete", "incomplete", "unknown"]
OpticalContaminationStatus = Literal["none", "possible", "present", "unknown"]
DeviceRole = Literal["axial_length", "refraction", "keratometry"]
AdherenceState = Literal["none", "partial", "full", "unknown"]
HarmonizationStatus = Literal[
    "canonical_same_stack",
    "harmonized_cross_stack",
    "mixed_unharmonized",
    "unknown",
]

OBSERVATION_CLASSES: tuple[ObservationClass, ...] = (
    "AL_CANONICAL_SAME_DEVICE",
    "AL_MIXED_DEVICE",
    "SER_CYCLO_CANONICAL",
    "SER_NONCYCLO",
    "SER_ORTHO_K_CONTAMINATED",
    "K_CANONICAL",
    "K_ORTHO_K_ON_TREATMENT",
    "UNKNOWN_PROVENANCE",
)
OBSERVATION_SUPPORT_STATUSES: tuple[ObservationSupportStatus, ...] = (
    "supported",
    "low_confidence",
    "blocked",
)
OBSERVATION_CHANNELS: tuple[ObservationChannel, ...] = (
    "axial_length",
    "spherical_equivalent",
    "keratometry",
)
REFRACTION_CLASSES: tuple[RefractionClass, ...] = ("canonical", "noncanonical")
DEVICE_ROLES: tuple[DeviceRole, ...] = ("axial_length", "refraction", "keratometry")
CYCLOPLEGIA_STATUSES: tuple[CycloplegiaStatus, ...] = ("complete", "partial", "none", "unknown")
CYCLOPLEGIA_EXCEPTION_STATUSES: tuple[CycloplegiaExceptionStatus, ...] = (
    "not_applicable",
    "documented_exception",
    "unknown",
)
WASHOUT_STATUSES: tuple[WashoutStatus, ...] = ("not_applicable", "complete", "incomplete", "unknown")
OPTICAL_CONTAMINATION_STATUSES: tuple[OpticalContaminationStatus, ...] = (
    "none",
    "possible",
    "present",
    "unknown",
)
ADHERENCE_STATES: tuple[AdherenceState, ...] = ("none", "partial", "full", "unknown")
HARMONIZATION_STATUSES: tuple[HarmonizationStatus, ...] = (
    "canonical_same_stack",
    "harmonized_cross_stack",
    "mixed_unharmonized",
    "unknown",
)


def _default_device_metadata() -> tuple["ObservationDeviceMetadata", ...]:
    return (
        ObservationDeviceMetadata(
            device_role="axial_length",
            manufacturer="CanonicalDemo",
            model="AXL-CANONICAL",
            software_version="1.0.0",
            site_device_id="AXL-DEFAULT",
            operator_code="OP-DEFAULT",
            measurement_order=1,
            time_of_day_local="09:00",
            harmonization_status="canonical_same_stack",
        ),
        ObservationDeviceMetadata(
            device_role="refraction",
            manufacturer="CanonicalDemo",
            model="SER-CANONICAL",
            software_version="1.0.0",
            site_device_id="SER-DEFAULT",
            operator_code="OP-DEFAULT",
            measurement_order=2,
            time_of_day_local="09:05",
            harmonization_status="canonical_same_stack",
        ),
        ObservationDeviceMetadata(
            device_role="keratometry",
            manufacturer="CanonicalDemo",
            model="KER-CANONICAL",
            software_version="1.0.0",
            site_device_id="KER-DEFAULT",
            operator_code="OP-DEFAULT",
            measurement_order=3,
            time_of_day_local="09:10",
            harmonization_status="canonical_same_stack",
        ),
    )


@dataclass(frozen=True)
class ObservationDeviceMetadata:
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
    calibration_date: str | None = None
    serial_hash: str | None = None

    def to_json_dict(self) -> dict[str, object]:
        return {
            "calibration_date": self.calibration_date,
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


@dataclass(frozen=True)
class ObservationSessionMetadata:
    mixed_device_with_previous_visits: bool = False
    software_changed_since_previous_visit: bool = False

    def to_json_dict(self) -> dict[str, object]:
        return {
            "mixed_device_with_previous_visits": self.mixed_device_with_previous_visits,
            "software_changed_since_previous_visit": self.software_changed_since_previous_visit,
        }


@dataclass(frozen=True)
class ObservationProvenance:
    """First-level deterministic provenance object for the observation operator.

    The latent state is not the observation. This object captures how the ideal
    clinical readout is filtered by acquisition context and which channels remain
    canonical, partial-only, or blocked for structural interpretation.
    """

    protocol_id: str = "canonical_protocol"
    refraction_class: RefractionClass = "canonical"
    cycloplegia_status: CycloplegiaStatus = "complete"
    cycloplegia_exception_status: CycloplegiaExceptionStatus = "not_applicable"
    cycloplegia_exception_reason_code: str | None = None
    orthokeratology_current_or_recent: bool = False
    orthokeratology_on_treatment: bool | None = None
    washout_status: WashoutStatus = "not_applicable"
    washout_hours: float | None = None
    optical_contamination_status: OpticalContaminationStatus = "none"
    adherence_state: AdherenceState = "unknown"
    source_of_adherence: str | None = None
    adherence_source_instrument: str | None = None
    session_metadata: ObservationSessionMetadata = field(default_factory=ObservationSessionMetadata)
    device_metadata: tuple[ObservationDeviceMetadata, ...] = field(default_factory=_default_device_metadata)
    axial_length_observable: bool = True
    spherical_equivalent_observable: bool = True
    keratometry_observable: bool = True
    device_axial_length_bias_mm: float = 0.0
    refractive_bias_D: float = 0.0
    keratometry_bias_D: float = 0.0

    def device_for_role(self, role: DeviceRole) -> ObservationDeviceMetadata | None:
        for item in self.device_metadata:
            if item.device_role == role:
                return item
        return None

    def to_json_dict(self) -> dict[str, object]:
        return {
            "axial_length_observable": self.axial_length_observable,
            "cycloplegia_status": self.cycloplegia_status,
            "cycloplegia_exception_reason_code": self.cycloplegia_exception_reason_code,
            "cycloplegia_exception_status": self.cycloplegia_exception_status,
            "adherence_source_instrument": self.adherence_source_instrument,
            "adherence_state": self.adherence_state,
            "device_axial_length_bias_mm": self.device_axial_length_bias_mm,
            "device_metadata": [item.to_json_dict() for item in self.device_metadata],
            "keratometry_bias_D": self.keratometry_bias_D,
            "keratometry_observable": self.keratometry_observable,
            "optical_contamination_status": self.optical_contamination_status,
            "orthokeratology_current_or_recent": self.orthokeratology_current_or_recent,
            "orthokeratology_on_treatment": self.orthokeratology_on_treatment,
            "protocol_id": self.protocol_id,
            "refraction_class": self.refraction_class,
            "refractive_bias_D": self.refractive_bias_D,
            "session_metadata": self.session_metadata.to_json_dict(),
            "source_of_adherence": self.source_of_adherence,
            "spherical_equivalent_observable": self.spherical_equivalent_observable,
            "washout_hours": self.washout_hours,
            "washout_status": self.washout_status,
        }


def _nonempty_text(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip())


def device_lineage_complete(device: ObservationDeviceMetadata | None) -> bool:
    if device is None:
        return False
    return (
        _nonempty_text(device.manufacturer)
        and _nonempty_text(device.model)
        and _nonempty_text(device.software_version)
        and _nonempty_text(device.site_device_id)
        and _nonempty_text(device.operator_code)
        and _nonempty_text(device.time_of_day_local)
        and isinstance(device.measurement_order, int)
        and device.measurement_order >= 1
        and device.harmonization_status in HARMONIZATION_STATUSES
    )


def provenance_reason_codes(provenance: ObservationProvenance) -> tuple[str, ...]:
    reasons: set[str] = set()
    ortho_k_policy = evaluate_ortho_k_policy(
        current_or_recent_use=provenance.orthokeratology_current_or_recent,
        orthokeratology_on_treatment=provenance.orthokeratology_on_treatment,
        washout_status=provenance.washout_status,
        washout_hours=provenance.washout_hours,
        optical_contamination_status=provenance.optical_contamination_status,
    )
    if provenance.protocol_id != "canonical_protocol":
        reasons.add("noncanonical_observation_protocol")
    if provenance.refraction_class != "canonical":
        reasons.add("noncanonical_refraction")
    if provenance.cycloplegia_status != "complete":
        reasons.add("noncanonical_cycloplegia")
        if provenance.cycloplegia_exception_status == "documented_exception":
            reasons.add("cycloplegia_exception_documented")
        else:
            reasons.add("cycloplegia_exception_not_documented")
    if provenance.washout_status == "incomplete":
        reasons.add("washout_incomplete")
    if provenance.orthokeratology_current_or_recent and provenance.washout_status != "complete":
        reasons.add("ortho_k_washout_incomplete_or_unknown")
    if provenance.optical_contamination_status in {"possible", "present"}:
        reasons.add("ortho_k_optical_contamination")
    reasons.update(ortho_k_policy.flags)
    reasons.update(ortho_k_policy.reason_codes)
    if provenance.session_metadata.mixed_device_with_previous_visits:
        reasons.add("mixed_device_session")
    if provenance.session_metadata.software_changed_since_previous_visit:
        reasons.add("software_changed_since_previous_visit")
    from myopia_twin.io.device_harmonization import classify_device_harmonization

    device_policy = classify_device_harmonization(
        devices=provenance.device_metadata,
        mixed_device_with_previous_visits=provenance.session_metadata.mixed_device_with_previous_visits,
        software_changed_since_previous_visit=provenance.session_metadata.software_changed_since_previous_visit,
    )
    reasons.update(device_policy.reason_codes)
    if not provenance.device_metadata:
        reasons.add("device_metadata_incomplete")
        reasons.add("unknown_observation_provenance")
    for role in DEVICE_ROLES:
        device = provenance.device_for_role(role)
        if device is None:
            reasons.add(f"{role}_device_role_missing")
            continue
        if not device_lineage_complete(device):
            reasons.add(f"{role}_device_lineage_incomplete")
        if not _nonempty_text(device.software_version):
            reasons.add("software_version_missing")
        if not _nonempty_text(device.operator_code):
            reasons.add("operator_metadata_missing")
        if not isinstance(device.measurement_order, int) or device.measurement_order < 1:
            reasons.add("measurement_order_missing")
        if not _nonempty_text(device.time_of_day_local):
            reasons.add("time_of_day_missing")
        if device.harmonization_status == "mixed_unharmonized":
            reasons.add(f"{role}_mixed_unharmonized")
    if abs(provenance.device_axial_length_bias_mm) > 0.0:
        reasons.add("device_axial_length_bias_declared")
    if abs(provenance.refractive_bias_D) > 0.0:
        reasons.add("refractive_bias_declared")
    if abs(provenance.keratometry_bias_D) > 0.0:
        reasons.add("keratometry_bias_declared")
    if not provenance.axial_length_observable:
        reasons.add("axial_length_channel_suppressed")
    if not provenance.spherical_equivalent_observable:
        reasons.add("spherical_equivalent_channel_suppressed")
    if not provenance.keratometry_observable:
        reasons.add("keratometry_channel_suppressed")
    return tuple(sorted(reasons))


def observation_low_confidence_reasons(provenance: ObservationProvenance) -> tuple[str, ...]:
    """Compatibility helper kept for fitter/reporting call sites.

    The name stays historical, but the returned reason codes may include both
    low-confidence and blocking provenance caveats.
    """

    return provenance_reason_codes(provenance)
