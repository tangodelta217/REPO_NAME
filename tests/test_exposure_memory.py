from math import isclose

from myopia_twin.control import (
    ExposureMemoryConfig,
    build_exposure_memory,
    build_exposure_step,
    control_transition_state,
    modality_semantics,
    resolve_exposure_memory_config,
    treatment_to_control_vector,
)
from myopia_twin.model.minimal import ControlVector


def test_exposure_memory_tracks_orthokeratology_stop_washout_and_contamination() -> None:
    memory = build_exposure_memory(
        (
            ControlVector(orthokeratology=1.0),
            ControlVector(orthokeratology=1.0),
            ControlVector(),
            ControlVector(),
        ),
        modality="orthokeratology",
        eta=0.5,
        washout_months=3,
        adherence_known=False,
    )

    assert memory.cumulative_effective_exposure_months == 2.0
    assert isclose(memory.memory_value, 0.375, abs_tol=1e-12)
    assert memory.currently_exposed is False
    assert memory.time_since_last_effective_exposure_months == 2
    assert memory.washout_active is True
    assert memory.washout_remaining_months == 1
    assert memory.transition_state == "discontinuation"
    assert memory.structural_channel_active is False
    assert memory.direct_optical_channel_active is False
    assert memory.observation_contamination_active is True
    assert memory.observation_contamination_state == "orthokeratology_washout"
    assert memory.rebound_support_state == "cessation_window"
    assert memory.adherence_known is False


def test_exposure_memory_reports_current_exposure_continuation_and_partial_adherence() -> None:
    memory = build_exposure_memory(
        (
            ControlVector(),
            ControlVector(atropine=0.5),
            ControlVector(atropine=1.0),
        ),
        modality="atropine",
    )

    assert memory.currently_exposed is True
    assert memory.trailing_effective_exposure_months == 1.5
    assert memory.time_since_last_effective_exposure_months == 0
    assert memory.washout_active is False
    assert memory.transition_state == "continuation"
    assert memory.adherence_state == "full"
    assert memory.points[1].partial_adherence is True
    assert memory.points[1].exposure_step.adherence_state == "partial"


def test_environment_semantics_stay_contextual_not_therapy_like() -> None:
    semantics = modality_semantics("environment")
    step = build_exposure_step(
        ControlVector(environment=0.75),
        modality="environment",
        adherence_known=False,
    )

    assert semantics.family == "context"
    assert semantics.counts_as_treatment_history is False
    assert semantics.switch_eligible is False
    assert step.structural_channel_active is True
    assert step.direct_optical_channel_active is False
    assert step.can_trigger_observation_contamination is False


def test_control_transition_states_cover_start_switch_interruption_and_discontinuation() -> None:
    none = ControlVector()
    atropine = ControlVector(atropine=1.0)
    ortho_k = ControlVector(orthokeratology=1.0)

    assert control_transition_state(None, atropine, modality="atropine") == "start"
    assert control_transition_state(atropine, atropine, modality="atropine") == "continuation"
    assert control_transition_state(atropine, ortho_k, modality="orthokeratology") == "switch"
    assert control_transition_state(atropine, none, modality="atropine") == "interruption"
    assert (
        control_transition_state(
            none,
            none,
            modality="atropine",
            gap_since_last_effective_months=3,
        )
        == "discontinuation"
    )


def test_orthokeratology_on_treatment_can_keep_structural_channel_active_with_contamination() -> None:
    memory = build_exposure_memory(
        (
            ControlVector(orthokeratology=1.0),
            ControlVector(orthokeratology=0.5),
        ),
        modality="orthokeratology",
        eta=0.8,
    )

    assert memory.currently_exposed is True
    assert memory.structural_channel_active is True
    assert memory.direct_optical_channel_active is True
    assert memory.observation_contamination_active is True
    assert memory.observation_contamination_state == "orthokeratology_on_treatment"
    assert memory.rebound_support_state == "not_applicable"
    assert memory.points[-1].partial_adherence is True


def test_exposure_memory_config_is_auditable_and_environment_never_counts_as_therapeutic_switch() -> None:
    config = resolve_exposure_memory_config(
        modality="environment",
        eta=0.25,
        adherence_known=False,
    )
    memory = build_exposure_memory(
        (
            ControlVector(environment=1.0),
            ControlVector(environment=0.5),
            ControlVector(),
        ),
        modality=config.modality,
        eta=config.eta,
        washout_months=config.washout_months,
        interruption_gap_months=config.interruption_gap_months,
        cessation_window_months=config.cessation_window_months,
        adherence_known=config.adherence_known,
        rebound_support_enabled=config.rebound_support_enabled,
    )

    assert isinstance(memory.config, ExposureMemoryConfig)
    assert memory.config == config
    assert isclose(memory.memory_value, 0.1875, abs_tol=1e-12)
    assert control_transition_state(
        ControlVector(atropine=1.0),
        ControlVector(environment=1.0),
        modality="environment",
    ) == "start"


def test_treatment_projection_can_keep_environment_exogenous() -> None:
    control = treatment_to_control_vector(
        "atropine",
        0.5,
        environment_exposure=0.25,
    )

    assert control.atropine == 0.5
    assert control.environment == 0.25
    assert control.orthokeratology == 0.0
