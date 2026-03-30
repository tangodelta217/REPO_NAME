from __future__ import annotations

from dataclasses import dataclass
from random import Random

from myopia_twin.control import build_exposure_memory, control_transition_state, treatment_to_control_vector
from myopia_twin.control.semantics import ExposureTransitionState
from myopia_twin.domain.types import TreatmentClass
from myopia_twin.model.minimal import ControlVector

TreatmentScenarioName = str


@dataclass(frozen=True)
class SyntheticTreatmentMonth:
    month_index: int
    treatment_class: TreatmentClass
    adherence_effective: float
    adherence_known: bool
    environment_exposure: float
    control: ControlVector
    episode_state: ExposureTransitionState
    exogenous_memory: dict[str, float]
    orthokeratology_contamination_active: bool
    cessation_stress_test: bool

    def to_json_dict(self) -> dict[str, object]:
        return {
            "adherence_effective": self.adherence_effective,
            "adherence_known": self.adherence_known,
            "cessation_stress_test": self.cessation_stress_test,
            "control": {
                "atropine": self.control.atropine,
                "environment": self.control.environment,
                "orthokeratology": self.control.orthokeratology,
                "soft_contact": self.control.soft_contact,
                "spectacles": self.control.spectacles,
            },
            "environment_exposure": self.environment_exposure,
            "episode_state": self.episode_state,
            "exogenous_memory": self.exogenous_memory,
            "month_index": self.month_index,
            "orthokeratology_contamination_active": self.orthokeratology_contamination_active,
            "treatment_class": self.treatment_class,
        }


@dataclass(frozen=True)
class SyntheticTreatmentPath:
    scenario_name: TreatmentScenarioName
    months: tuple[SyntheticTreatmentMonth, ...]

    def month(self, month_index: int) -> SyntheticTreatmentMonth:
        return self.months[month_index]

    def to_json_dict(self) -> dict[str, object]:
        return {
            "months": [item.to_json_dict() for item in self.months],
            "scenario_name": self.scenario_name,
        }


_SCENARIOS: tuple[TreatmentScenarioName, ...] = (
    "observation_only",
    "stable_atropine",
    "stable_spectacles",
    "stable_soft_cl",
    "stable_ortho_k",
    "switch_atropine_to_soft_cl",
    "ortho_k_recent_washout",
    "stabilized_post_ortho_k",
    "cessation_stress_test",
)


def available_treatment_scenarios() -> tuple[TreatmentScenarioName, ...]:
    return _SCENARIOS


def _environment_series(rng: Random, total_months: int) -> list[float]:
    baseline = rng.uniform(0.10, 0.60)
    values: list[float] = []
    for month_index in range(total_months + 1):
        seasonal = 0.08 if month_index % 12 in {4, 5, 6, 7} else -0.04
        local = rng.uniform(-0.05, 0.05)
        values.append(max(0.0, min(1.0, baseline + seasonal + local)))
    return values


def _scenario_treatment_class(scenario_name: str, month_index: int, total_months: int) -> TreatmentClass:
    if scenario_name == "observation_only":
        return "observation"
    if scenario_name == "stable_atropine":
        return "atropine"
    if scenario_name == "stable_spectacles":
        return "myopia_control_spectacles"
    if scenario_name == "stable_soft_cl":
        return "multifocal_soft_cl"
    if scenario_name == "stable_ortho_k":
        return "orthokeratology"
    if scenario_name == "switch_atropine_to_soft_cl":
        return "atropine" if month_index < max(6, total_months // 2) else "multifocal_soft_cl"
    if scenario_name == "ortho_k_recent_washout":
        return "orthokeratology" if month_index < max(9, total_months - 3) else "observation"
    if scenario_name == "stabilized_post_ortho_k":
        return "orthokeratology" if month_index < 6 else "observation"
    if scenario_name == "cessation_stress_test":
        if month_index < 12:
            return "atropine"
        if month_index < 18:
            return "observation"
        return "atropine"
    raise ValueError(f"unknown synthetic treatment scenario: {scenario_name}")


def _scenario_adherence(rng: Random, scenario_name: str, treatment_class: TreatmentClass, month_index: int) -> float:
    if treatment_class == "observation":
        return 1.0
    if scenario_name == "cessation_stress_test" and month_index >= 18:
        return 0.5 if month_index % 2 == 0 else 0.75
    if scenario_name == "ortho_k_recent_washout" and treatment_class == "orthokeratology":
        return 1.0
    return rng.choice((0.5, 0.75, 1.0))


def _episode_state(
    previous_control: ControlVector | None,
    current_control: ControlVector,
    *,
    treatment_class: TreatmentClass,
) -> ExposureTransitionState:
    modality = {
        "atropine": "atropine",
        "myopia_control_spectacles": "spectacles",
        "multifocal_soft_cl": "soft_contact",
        "orthokeratology": "orthokeratology",
    }.get(treatment_class)
    if modality is not None:
        return control_transition_state(previous_control, current_control, modality=modality)
    if previous_control is not None and any(previous_control.as_tuple()[:4]):
        for previous_modality in ("orthokeratology", "soft_contact", "spectacles", "atropine"):
            if getattr(previous_control, previous_modality if previous_modality != "soft_contact" else "soft_contact") > 0.0:
                return control_transition_state(previous_control, current_control, modality=previous_modality)
    return "inactive"


def generate_treatment_path(
    *,
    rng: Random,
    total_months: int,
    scenario_name: str,
) -> SyntheticTreatmentPath:
    if scenario_name not in _SCENARIOS:
        raise ValueError(f"unknown treatment scenario: {scenario_name}")

    environment_series = _environment_series(rng, total_months)
    controls: list[ControlVector] = []
    raw_classes: list[TreatmentClass] = []
    adherence_values: list[float] = []
    previous_control: ControlVector | None = None
    episode_states: list[ExposureTransitionState] = []

    for month_index in range(total_months + 1):
        treatment_class = _scenario_treatment_class(scenario_name, month_index, total_months)
        adherence_effective = _scenario_adherence(rng, scenario_name, treatment_class, month_index)
        control = treatment_to_control_vector(
            treatment_class,
            adherence_effective,
            environment_exposure=environment_series[month_index],
        )
        controls.append(control)
        raw_classes.append(treatment_class)
        adherence_values.append(adherence_effective)
        episode_states.append(
            _episode_state(
                previous_control,
                control,
                treatment_class=treatment_class,
            )
        )
        previous_control = control

    memory_by_modality = {
        modality: build_exposure_memory(tuple(controls), modality=modality, eta=0.7, washout_months=3, adherence_known=True)
        for modality in ("atropine", "spectacles", "soft_contact", "orthokeratology", "environment")
    }

    months: list[SyntheticTreatmentMonth] = []
    for month_index, (control, treatment_class, adherence_effective, episode_state) in enumerate(
        zip(controls, raw_classes, adherence_values, episode_states, strict=True)
    ):
        exogenous_memory = {
            modality: memory.points[month_index].memory_value
            for modality, memory in memory_by_modality.items()
        }
        orthok_memory = memory_by_modality["orthokeratology"].points[month_index]
        months.append(
            SyntheticTreatmentMonth(
                month_index=month_index,
                treatment_class=treatment_class,
                adherence_effective=adherence_effective,
                adherence_known=treatment_class != "observation",
                environment_exposure=control.environment,
                control=control,
                episode_state=episode_state,
                exogenous_memory=exogenous_memory,
                orthokeratology_contamination_active=orthok_memory.observation_contamination_active,
                cessation_stress_test=(
                    scenario_name == "cessation_stress_test"
                    and month_index >= 12
                    and treatment_class == "observation"
                ),
            )
        )
    return SyntheticTreatmentPath(scenario_name=scenario_name, months=tuple(months))
