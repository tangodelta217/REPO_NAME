from __future__ import annotations

from dataclasses import dataclass

from myopia_twin.model.minimal import ControlVector

COUNTERFACTUAL_OUTPUT_RANKING_BASIS = "axial_length_primary"


@dataclass(frozen=True)
class CounterfactualScenario:
    name: str
    control: ControlVector
    description: str
    ranking_enabled: bool = True
    experimental: bool = False
    modality_class: str = "standard"


DEFAULT_COUNTERFACTUAL_STRATEGIES: tuple[CounterfactualScenario, ...] = (
    CounterfactualScenario(
        name="no_treatment",
        control=ControlVector(),
        description="Observation without active treatment control.",
        modality_class="baseline",
    ),
    CounterfactualScenario(
        name="environment",
        control=ControlVector(environment=1.0),
        description="Behavioral / environmental prescription only.",
        modality_class="contextual_exposure",
    ),
    CounterfactualScenario(
        name="atropine",
        control=ControlVector(atropine=1.0),
        description="Atropine with full effective exposure.",
        modality_class="treatment",
    ),
    CounterfactualScenario(
        name="orthokeratology",
        control=ControlVector(orthokeratology=1.0),
        description="Orthokeratology with structural and direct optical channel.",
        modality_class="treatment",
    ),
)


EXPERIMENTAL_COUNTERFACTUAL_STRATEGIES: tuple[CounterfactualScenario, ...] = (
    CounterfactualScenario(
        name="spectacles",
        control=ControlVector(spectacles=1.0),
        description="Spectacle control scenario kept outside individualized ranking by default.",
        ranking_enabled=False,
        experimental=True,
        modality_class="experimental",
    ),
    CounterfactualScenario(
        name="soft_contact",
        control=ControlVector(soft_contact=1.0),
        description="Soft contact lens scenario kept outside individualized ranking by default.",
        ranking_enabled=False,
        experimental=True,
        modality_class="experimental",
    ),
)


def default_counterfactual_scenarios(
    *,
    include_experimental: bool = False,
) -> tuple[CounterfactualScenario, ...]:
    if include_experimental:
        return DEFAULT_COUNTERFACTUAL_STRATEGIES + EXPERIMENTAL_COUNTERFACTUAL_STRATEGIES
    return DEFAULT_COUNTERFACTUAL_STRATEGIES


def ranking_enabled_scenarios(
    scenarios: tuple[CounterfactualScenario, ...],
) -> tuple[CounterfactualScenario, ...]:
    return tuple(item for item in scenarios if item.ranking_enabled)
