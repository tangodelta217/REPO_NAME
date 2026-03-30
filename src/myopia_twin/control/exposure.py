from __future__ import annotations

from dataclasses import dataclass

from myopia_twin.domain.types import TreatmentClass
from myopia_twin.model.minimal import ControlVector
from myopia_twin.control.semantics import (
    AdherenceState,
    ExposureFamily,
    ExposureModality,
    clamp_effective_exposure,
    control_value,
    modality_semantics,
    adherence_state_from_exposure,
)


@dataclass(frozen=True)
class ExposureStep:
    month_index: int
    modality: ExposureModality
    family: ExposureFamily
    effective_exposure: float
    adherence_known: bool
    adherence_state: AdherenceState
    structural_channel_active: bool
    direct_optical_channel_active: bool
    counts_as_treatment_history: bool
    can_trigger_observation_contamination: bool
    symbol: str


def build_exposure_step(
    control: ControlVector,
    *,
    modality: ExposureModality,
    month_index: int = 0,
    adherence_known: bool = True,
) -> ExposureStep:
    semantics = modality_semantics(modality)
    effective_exposure = clamp_effective_exposure(control_value(control, modality))
    adherence_state = adherence_state_from_exposure(
        effective_exposure,
        adherence_known=adherence_known or semantics.family == "context",
    )
    return ExposureStep(
        month_index=month_index,
        modality=modality,
        family=semantics.family,
        effective_exposure=effective_exposure,
        adherence_known=adherence_known,
        adherence_state=adherence_state,
        structural_channel_active=(
            semantics.projects_to_structural_channel and effective_exposure > 0.0
        ),
        direct_optical_channel_active=(
            semantics.projects_to_direct_optical_channel and effective_exposure > 0.0
        ),
        counts_as_treatment_history=semantics.counts_as_treatment_history,
        can_trigger_observation_contamination=semantics.can_trigger_observation_contamination,
        symbol=semantics.symbol,
    )


def decompose_control_vector(
    control: ControlVector,
    *,
    month_index: int = 0,
    adherence_known: bool = True,
) -> tuple[ExposureStep, ...]:
    return tuple(
        build_exposure_step(
            control,
            modality=modality,
            month_index=month_index,
            adherence_known=adherence_known,
        )
        for modality in ("atropine", "spectacles", "soft_contact", "orthokeratology", "environment")
    )


def treatment_to_control_vector(
    treatment_class: TreatmentClass,
    adherence_effective: float,
    *,
    environment_exposure: float = 0.0,
) -> ControlVector:
    adherence = clamp_effective_exposure(adherence_effective)
    environment = clamp_effective_exposure(environment_exposure)
    if treatment_class == "atropine":
        return ControlVector(atropine=adherence, environment=environment)
    if treatment_class == "myopia_control_spectacles":
        return ControlVector(spectacles=adherence, environment=environment)
    if treatment_class == "multifocal_soft_cl":
        return ControlVector(soft_contact=adherence, environment=environment)
    if treatment_class == "orthokeratology":
        return ControlVector(orthokeratology=adherence, environment=environment)
    if treatment_class == "combination":
        return ControlVector(atropine=adherence, spectacles=adherence, environment=environment)
    return ControlVector(environment=environment)
