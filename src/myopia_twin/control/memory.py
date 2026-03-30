from __future__ import annotations

from dataclasses import dataclass

from myopia_twin.control.exposure import ExposureStep, build_exposure_step
from myopia_twin.control.semantics import (
    AdherenceState,
    ExposureModality,
    ExposureTransitionState,
    ObservationContaminationState,
    ReboundSupportState,
    clamp_effective_exposure,
    control_transition_state,
    modality_semantics,
)
from myopia_twin.model.minimal import ControlVector


@dataclass(frozen=True)
class ExposureMemoryConfig:
    """Auditable configuration for the exogenous memory of one modality."""

    modality: ExposureModality
    eta: float = 0.7
    washout_months: int = 0
    interruption_gap_months: int = 1
    cessation_window_months: int = 3
    adherence_known: bool = True
    rebound_support_enabled: bool = True


@dataclass(frozen=True)
class ExposureMemoryPoint:
    month_index: int
    exposure_step: ExposureStep
    memory_value: float
    cumulative_effective_exposure_months: float
    trailing_effective_exposure_months: float
    time_since_last_effective_exposure_months: int | None
    transition_state: ExposureTransitionState
    partial_adherence: bool
    washout_active: bool
    washout_remaining_months: int
    observation_contamination_active: bool
    observation_contamination_state: ObservationContaminationState
    rebound_support_state: ReboundSupportState


@dataclass(frozen=True)
class ExposureMemory:
    config: ExposureMemoryConfig
    modality: ExposureModality
    eta: float
    cumulative_effective_exposure_months: float
    trailing_effective_exposure_months: float
    last_effective_exposure: float
    currently_exposed: bool
    time_since_last_effective_exposure_months: int | None
    washout_active: bool
    washout_remaining_months: int
    adherence_known: bool
    memory_value: float
    transition_state: ExposureTransitionState
    adherence_state: AdherenceState
    partial_adherence: bool
    structural_channel_active: bool
    direct_optical_channel_active: bool
    observation_contamination_active: bool
    observation_contamination_state: ObservationContaminationState
    rebound_support_state: ReboundSupportState
    points: tuple[ExposureMemoryPoint, ...]


def resolve_exposure_memory_config(
    *,
    modality: ExposureModality,
    eta: float = 0.7,
    washout_months: int = 0,
    interruption_gap_months: int = 1,
    cessation_window_months: int = 3,
    adherence_known: bool = True,
    rebound_support_enabled: bool = True,
) -> ExposureMemoryConfig:
    """Return the explicit config used to build E_t^(m).

    The repo keeps eta configurable and auditable, but this config remains
    operational metadata. It is not estimated as part of x_t.
    """

    return ExposureMemoryConfig(
        modality=modality,
        eta=eta,
        washout_months=washout_months,
        interruption_gap_months=interruption_gap_months,
        cessation_window_months=cessation_window_months,
        adherence_known=adherence_known,
        rebound_support_enabled=rebound_support_enabled,
    )


def _validate_config(config: ExposureMemoryConfig) -> None:
    if not 0.0 <= config.eta <= 1.0:
        raise ValueError("eta must lie in [0, 1]")
    if config.washout_months < 0:
        raise ValueError("washout_months must be non-negative")
    if config.interruption_gap_months < 0:
        raise ValueError("interruption_gap_months must be non-negative")
    if config.cessation_window_months < 0:
        raise ValueError("cessation_window_months must be non-negative")


def _contamination_state(
    *,
    step: ExposureStep,
    washout_active: bool,
) -> ObservationContaminationState:
    if step.modality != "orthokeratology" or not step.can_trigger_observation_contamination:
        return "none"
    if step.effective_exposure > 0.0:
        return "orthokeratology_on_treatment"
    if washout_active:
        return "orthokeratology_washout"
    return "none"


def _rebound_support_state(
    *,
    semantics_family: str,
    currently_exposed: bool,
    time_since_last_effective_exposure_months: int | None,
    cessation_window_months: int,
    rebound_support_enabled: bool,
) -> ReboundSupportState:
    if semantics_family != "treatment":
        return "not_applicable"
    if currently_exposed or time_since_last_effective_exposure_months is None:
        return "not_applicable"
    if time_since_last_effective_exposure_months <= cessation_window_months:
        return "cessation_window"
    if rebound_support_enabled:
        return "rebound_scenario_supported"
    return "not_applicable"


def build_exposure_memory(
    controls: tuple[ControlVector, ...],
    *,
    modality: ExposureModality,
    eta: float = 0.7,
    washout_months: int = 0,
    interruption_gap_months: int = 1,
    cessation_window_months: int = 3,
    adherence_known: bool = True,
    rebound_support_enabled: bool = True,
) -> ExposureMemory:
    """Build exogenous exposure memory E_t^(m) external to x_t.

    Operational recurrence:

    E_t^(m) = u_t^(m) + eta_m * E_{t-1}^(m), with E_{-1}^(m) = 0.

    This memory is auditable and configurable, but it is not promoted to a
    latent state of the canonical dynamical core.

    The reported ``memory_value`` is the terminal E_t^(m) after replaying the
    full control history passed to this function, so zero-exposure months decay
    the retained memory by ``eta_m`` rather than freezing it.
    """

    config = resolve_exposure_memory_config(
        modality=modality,
        eta=eta,
        washout_months=washout_months,
        interruption_gap_months=interruption_gap_months,
        cessation_window_months=cessation_window_months,
        adherence_known=adherence_known,
        rebound_support_enabled=rebound_support_enabled,
    )
    _validate_config(config)

    points: list[ExposureMemoryPoint] = []
    cumulative = 0.0
    trailing = 0.0
    memory_value = 0.0
    time_since_last_effective: int | None = None
    previous_control: ControlVector | None = None
    semantics = modality_semantics(modality)

    for month_index, control in enumerate(controls):
        step = build_exposure_step(
            control,
            modality=modality,
            month_index=month_index,
            adherence_known=config.adherence_known,
        )
        effective = clamp_effective_exposure(step.effective_exposure)
        memory_value = effective + config.eta * memory_value
        cumulative += effective
        if effective > 0.0:
            trailing = trailing + effective if trailing > 0.0 else effective
            time_since_last_effective = 0
        else:
            trailing = 0.0
            if time_since_last_effective is not None:
                time_since_last_effective += 1

        transition_state = control_transition_state(
            previous_control,
            control,
            modality=modality,
            interruption_gap_months=config.interruption_gap_months,
            gap_since_last_effective_months=time_since_last_effective,
        )
        washout_active = (
            modality == "orthokeratology"
            and effective <= 0.0
            and time_since_last_effective is not None
            and time_since_last_effective <= config.washout_months
        )
        washout_remaining = 0
        if washout_active and time_since_last_effective is not None:
            washout_remaining = max(config.washout_months - time_since_last_effective, 0)
        contamination_state = _contamination_state(
            step=step,
            washout_active=washout_active,
        )
        contamination_active = contamination_state != "none"
        rebound_state = _rebound_support_state(
            semantics_family=semantics.family,
            currently_exposed=effective > 0.0,
            time_since_last_effective_exposure_months=time_since_last_effective,
            cessation_window_months=config.cessation_window_months,
            rebound_support_enabled=config.rebound_support_enabled,
        )
        points.append(
            ExposureMemoryPoint(
                month_index=month_index,
                exposure_step=step,
                memory_value=memory_value,
                cumulative_effective_exposure_months=cumulative,
                trailing_effective_exposure_months=trailing,
                time_since_last_effective_exposure_months=time_since_last_effective,
                transition_state=transition_state,
                partial_adherence=step.adherence_state == "partial",
                washout_active=washout_active,
                washout_remaining_months=washout_remaining,
                observation_contamination_active=contamination_active,
                observation_contamination_state=contamination_state,
                rebound_support_state=rebound_state,
            )
        )
        previous_control = control

    if points:
        last_point = points[-1]
        last_step = last_point.exposure_step
        return ExposureMemory(
            config=config,
            modality=modality,
            eta=config.eta,
            cumulative_effective_exposure_months=last_point.cumulative_effective_exposure_months,
            trailing_effective_exposure_months=last_point.trailing_effective_exposure_months,
            last_effective_exposure=last_step.effective_exposure,
            currently_exposed=last_step.effective_exposure > 0.0,
            time_since_last_effective_exposure_months=last_point.time_since_last_effective_exposure_months,
            washout_active=last_point.washout_active,
            washout_remaining_months=last_point.washout_remaining_months,
            adherence_known=config.adherence_known,
            memory_value=last_point.memory_value,
            transition_state=last_point.transition_state,
            adherence_state=last_step.adherence_state,
            partial_adherence=last_point.partial_adherence,
            structural_channel_active=last_step.structural_channel_active,
            direct_optical_channel_active=last_step.direct_optical_channel_active,
            observation_contamination_active=last_point.observation_contamination_active,
            observation_contamination_state=last_point.observation_contamination_state,
            rebound_support_state=last_point.rebound_support_state,
            points=tuple(points),
        )

    return ExposureMemory(
        config=config,
        modality=modality,
        eta=config.eta,
        cumulative_effective_exposure_months=0.0,
        trailing_effective_exposure_months=0.0,
        last_effective_exposure=0.0,
        currently_exposed=False,
        time_since_last_effective_exposure_months=None,
        washout_active=False,
        washout_remaining_months=0,
        adherence_known=config.adherence_known,
        memory_value=0.0,
        transition_state="inactive",
        adherence_state="none",
        partial_adherence=False,
        structural_channel_active=False,
        direct_optical_channel_active=False,
        observation_contamination_active=False,
        observation_contamination_state="none",
        rebound_support_state="not_applicable",
        points=(),
    )
