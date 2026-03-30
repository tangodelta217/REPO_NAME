from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from myopia_twin.io.patient_loader import NormalizedEyeVisit, NormalizedPatientRecord
from myopia_twin.io.regime_classifier import PatientRegimeClassification

Regime = Literal["A", "B", "C", "D"]
DeviceStratum = Literal["same_device", "harmonized_device", "mixed_unharmonized"]
CycloplegiaStratum = Literal["cycloplegic_canonical", "noncanonical"]
OrthoKStratum = Literal[
    "no_current_or_recent_ortho_k",
    "current_or_recent_ortho_k_with_complete_washout_and_no_contamination",
    "ortho_k_blocked_from_unlock",
]

DEFAULT_HORIZONS = (12, 24, 36)


@dataclass(frozen=True)
class HorizonCell:
    patient_id: str
    eye: str
    regime: Regime
    horizon_months: int
    available: bool
    device_stratum: DeviceStratum
    cycloplegia_stratum: CycloplegiaStratum
    ortho_k_stratum: OrthoKStratum
    fit_supported: bool
    unsupported_reason: str | None
    confidence_flags: tuple[str, ...]
    outcome_visit_index: int | None
    source_visit_indices: tuple[int, ...]

    def to_json_dict(self) -> dict[str, object]:
        return {
            "available": self.available,
            "confidence_flags": list(self.confidence_flags),
            "cycloplegia_stratum": self.cycloplegia_stratum,
            "device_stratum": self.device_stratum,
            "eye": self.eye,
            "fit_supported": self.fit_supported,
            "horizon_months": self.horizon_months,
            "ortho_k_stratum": self.ortho_k_stratum,
            "outcome_visit_index": self.outcome_visit_index,
            "patient_id": self.patient_id,
            "regime": self.regime,
            "source_visit_indices": list(self.source_visit_indices),
            "unsupported_reason": self.unsupported_reason,
        }


def _history_for_horizon(history: tuple[NormalizedEyeVisit, ...], horizon_months: int) -> tuple[NormalizedEyeVisit, ...]:
    if not history:
        return ()
    selected: list[NormalizedEyeVisit] = []
    for visit in history:
        selected.append(visit)
        if visit.months_from_baseline >= horizon_months:
            return tuple(selected)
    return tuple(selected)


def _device_stratum(history: tuple[NormalizedEyeVisit, ...]) -> DeviceStratum:
    if any(
        device.harmonization_status == "mixed_unharmonized"
        for visit in history
        for device in visit.observational_metadata.device_metadata
    ):
        return "mixed_unharmonized"

    site_device_ids = {
        (device.device_role, device.site_device_id)
        for visit in history
        for device in visit.observational_metadata.device_metadata
    }
    harmonized = any(
        device.harmonization_status == "harmonized_cross_stack"
        for visit in history
        for device in visit.observational_metadata.device_metadata
    )
    roles = {
        device.device_role
        for visit in history
        for device in visit.observational_metadata.device_metadata
    }
    if roles and all(sum(1 for role, _ in site_device_ids if role == current_role) == 1 for current_role in roles) and not harmonized:
        return "same_device"
    return "harmonized_device"


def _cycloplegia_stratum(history: tuple[NormalizedEyeVisit, ...]) -> CycloplegiaStratum:
    if all(
        visit.observational_metadata.refraction_context.refraction_class == "canonical"
        and visit.observational_metadata.refraction_context.cycloplegia_status == "complete"
        for visit in history
    ):
        return "cycloplegic_canonical"
    return "noncanonical"


def _ortho_k_stratum(history: tuple[NormalizedEyeVisit, ...]) -> OrthoKStratum:
    relevant = [visit.observational_metadata.ortho_k_status for visit in history]
    if not any(item.current_or_recent_use for item in relevant):
        return "no_current_or_recent_ortho_k"
    if all(
        (not item.current_or_recent_use)
        or (
            item.washout_status == "complete"
            and item.optical_contamination_status == "none"
        )
        for item in relevant
    ):
        return "current_or_recent_ortho_k_with_complete_washout_and_no_contamination"
    return "ortho_k_blocked_from_unlock"


def assign_device_stratum(history: tuple[NormalizedEyeVisit, ...]) -> DeviceStratum:
    return _device_stratum(history)


def assign_cycloplegia_stratum(history: tuple[NormalizedEyeVisit, ...]) -> CycloplegiaStratum:
    return _cycloplegia_stratum(history)


def assign_ortho_k_stratum(history: tuple[NormalizedEyeVisit, ...]) -> OrthoKStratum:
    return _ortho_k_stratum(history)


def build_horizon_cells(
    record: NormalizedPatientRecord,
    classification: PatientRegimeClassification,
    *,
    horizons_months: tuple[int, ...] = DEFAULT_HORIZONS,
) -> tuple[HorizonCell, ...]:
    classification_by_eye = {item.eye: item for item in classification.eyes}
    cells: list[HorizonCell] = []
    for eye in record.available_eyes:
        history = record.eye_history(eye)
        eye_classification = classification_by_eye[eye]
        for horizon_months in horizons_months:
            selected_history = _history_for_horizon(history, horizon_months)
            available = bool(selected_history) and selected_history[-1].months_from_baseline >= horizon_months
            cells.append(
                HorizonCell(
                    patient_id=record.patient_id,
                    eye=eye,
                    regime=eye_classification.regime,
                    horizon_months=horizon_months,
                    available=available,
                    device_stratum=_device_stratum(selected_history),
                    cycloplegia_stratum=_cycloplegia_stratum(selected_history),
                    ortho_k_stratum=_ortho_k_stratum(selected_history),
                    fit_supported=eye_classification.supported_for_individual_fit,
                    unsupported_reason=eye_classification.unsupported_reason,
                    confidence_flags=eye_classification.confidence_flags,
                    outcome_visit_index=(selected_history[-1].visit_index if available else None),
                    source_visit_indices=tuple(visit.visit_index for visit in selected_history),
                )
            )
    return tuple(cells)
