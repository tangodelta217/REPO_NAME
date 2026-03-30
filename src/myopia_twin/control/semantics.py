from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from myopia_twin.model.minimal import ControlVector

ExposureModality = Literal[
    "atropine",
    "spectacles",
    "soft_contact",
    "orthokeratology",
    "environment",
]
ExposureFamily = Literal["treatment", "context"]
ExposureTransitionState = Literal[
    "inactive",
    "start",
    "continuation",
    "switch",
    "discontinuation",
    "interruption",
]
AdherenceState = Literal["none", "partial", "full", "unknown"]
ObservationContaminationState = Literal["none", "orthokeratology_on_treatment", "orthokeratology_washout"]
ReboundSupportState = Literal["not_applicable", "cessation_window", "rebound_scenario_supported"]

CANONICAL_MODALITY_ORDER: tuple[ExposureModality, ...] = (
    "atropine",
    "spectacles",
    "soft_contact",
    "orthokeratology",
    "environment",
)
THERAPEUTIC_MODALITIES: tuple[ExposureModality, ...] = (
    "atropine",
    "spectacles",
    "soft_contact",
    "orthokeratology",
)
CONTEXTUAL_MODALITIES: tuple[ExposureModality, ...] = ("environment",)


@dataclass(frozen=True)
class ModalitySemantics:
    modality: ExposureModality
    symbol: str
    family: ExposureFamily
    counts_as_treatment_history: bool
    projects_to_structural_channel: bool
    projects_to_direct_optical_channel: bool
    can_trigger_observation_contamination: bool
    switch_eligible: bool
    notes: str


CANONICAL_MODALITY_SEMANTICS: dict[ExposureModality, ModalitySemantics] = {
    "atropine": ModalitySemantics(
        modality="atropine",
        symbol="u_AT",
        family="treatment",
        counts_as_treatment_history=True,
        projects_to_structural_channel=True,
        projects_to_direct_optical_channel=False,
        can_trigger_observation_contamination=False,
        switch_eligible=True,
        notes="Therapeutic channel in beta_C only.",
    ),
    "spectacles": ModalitySemantics(
        modality="spectacles",
        symbol="u_SP",
        family="treatment",
        counts_as_treatment_history=True,
        projects_to_structural_channel=True,
        projects_to_direct_optical_channel=False,
        can_trigger_observation_contamination=False,
        switch_eligible=True,
        notes="Therapeutic channel in beta_C only.",
    ),
    "soft_contact": ModalitySemantics(
        modality="soft_contact",
        symbol="u_SCL",
        family="treatment",
        counts_as_treatment_history=True,
        projects_to_structural_channel=True,
        projects_to_direct_optical_channel=False,
        can_trigger_observation_contamination=False,
        switch_eligible=True,
        notes="Therapeutic channel in beta_C only.",
    ),
    "orthokeratology": ModalitySemantics(
        modality="orthokeratology",
        symbol="u_OK",
        family="treatment",
        counts_as_treatment_history=True,
        projects_to_structural_channel=True,
        projects_to_direct_optical_channel=True,
        can_trigger_observation_contamination=True,
        switch_eligible=True,
        notes="Therapeutic structural channel plus direct optical/corneal beta_N channel.",
    ),
    "environment": ModalitySemantics(
        modality="environment",
        symbol="u_ENV",
        family="context",
        counts_as_treatment_history=False,
        projects_to_structural_channel=True,
        projects_to_direct_optical_channel=False,
        can_trigger_observation_contamination=False,
        switch_eligible=False,
        notes="Contextual/exposure channel. It may enter beta_C but is not treated as a therapy episode.",
    ),
}


def modality_semantics(modality: ExposureModality) -> ModalitySemantics:
    return CANONICAL_MODALITY_SEMANTICS[modality]


def control_value(control: ControlVector, modality: ExposureModality) -> float:
    if modality == "atropine":
        return control.atropine
    if modality == "spectacles":
        return control.spectacles
    if modality == "soft_contact":
        return control.soft_contact
    if modality == "orthokeratology":
        return control.orthokeratology
    return control.environment


def clamp_effective_exposure(value: float) -> float:
    return max(0.0, min(1.0, value))


def adherence_state_from_exposure(
    value: float,
    *,
    adherence_known: bool,
) -> AdherenceState:
    if value <= 0.0:
        return "none"
    if not adherence_known:
        return "unknown"
    if value < 1.0:
        return "partial"
    return "full"


def active_modalities(
    control: ControlVector,
    *,
    include_context: bool = True,
) -> tuple[ExposureModality, ...]:
    return tuple(
        modality
        for modality in CANONICAL_MODALITY_ORDER
        if (include_context or modality_semantics(modality).family == "treatment")
        and clamp_effective_exposure(control_value(control, modality)) > 0.0
    )


def active_therapeutic_modalities(control: ControlVector) -> tuple[ExposureModality, ...]:
    return active_modalities(control, include_context=False)


def control_transition_state(
    previous_control: ControlVector | None,
    current_control: ControlVector,
    *,
    modality: ExposureModality,
    interruption_gap_months: int = 1,
    gap_since_last_effective_months: int | None = None,
) -> ExposureTransitionState:
    semantics = modality_semantics(modality)
    current_value = clamp_effective_exposure(control_value(current_control, modality))
    previous_value = (
        0.0
        if previous_control is None
        else clamp_effective_exposure(control_value(previous_control, modality))
    )
    previous_active_other_treatments = ()
    current_active_other_treatments = ()
    if previous_control is not None:
        previous_active_other_treatments = tuple(
            item
            for item in active_therapeutic_modalities(previous_control)
            if item != modality
        )
    current_active_other_treatments = tuple(
        item
        for item in active_therapeutic_modalities(current_control)
        if item != modality
    )

    if current_value > 0.0:
        if previous_value > 0.0:
            return "continuation"
        if semantics.switch_eligible and previous_active_other_treatments:
            return "switch"
        return "start"

    if previous_value > 0.0:
        if semantics.switch_eligible and current_active_other_treatments:
            return "switch"
        return "interruption" if interruption_gap_months >= 1 else "discontinuation"

    if gap_since_last_effective_months is None:
        return "inactive"
    if gap_since_last_effective_months <= interruption_gap_months:
        return "interruption"
    return "discontinuation"
