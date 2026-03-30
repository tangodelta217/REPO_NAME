from __future__ import annotations

from dataclasses import dataclass

from myopia_twin.experiments.counterfactual import (
    CounterfactualScenario,
    CounterfactualTrajectory,
    DEFAULT_COUNTERFACTUAL_STRATEGIES,
    run_counterfactual_scenarios,
)
from myopia_twin.inference.abstention import AbstentionDecision, PairwiseRelationName, decide_abstention
from myopia_twin.inference.set_valued import SetValuedFitResult
from myopia_twin.model.minimal import ChildParams, MinimalState, PopulationParams


@dataclass(frozen=True)
class RobustPairwiseRelation:
    left_scenario: str
    right_scenario: str
    relation: PairwiseRelationName


@dataclass(frozen=True)
class RobustScenarioSummary:
    scenario_name: str
    min_final_axial_length_mm: float
    max_final_axial_length_mm: float
    min_final_spherical_equivalent_D: float
    max_final_spherical_equivalent_D: float
    robustly_maximal: bool


@dataclass(frozen=True)
class RobustRankingResult:
    decision: AbstentionDecision
    pairwise_relations: tuple[RobustPairwiseRelation, ...]
    scenario_summaries: tuple[RobustScenarioSummary, ...]


@dataclass(frozen=True)
class RobustCounterfactualBasis:
    child: ChildParams
    last_state: MinimalState


def _relation_from_samples(
    left: tuple[CounterfactualTrajectory, ...],
    right: tuple[CounterfactualTrajectory, ...],
    *,
    tolerance_mm: float,
) -> PairwiseRelationName:
    deltas = tuple(
        left_item.final_axial_length_mm - right_item.final_axial_length_mm
        for left_item, right_item in zip(left, right)
    )
    if all(abs(delta) <= tolerance_mm for delta in deltas):
        return "tie"
    if all(delta <= tolerance_mm for delta in deltas) and any(delta < -tolerance_mm for delta in deltas):
        return "left_dominates"
    if all(delta >= -tolerance_mm for delta in deltas) and any(delta > tolerance_mm for delta in deltas):
        return "right_dominates"
    return "incomparable"


def robust_partial_order(
    trajectory_samples: dict[str, tuple[CounterfactualTrajectory, ...]],
    *,
    tolerance_mm: float = 1e-9,
) -> tuple[RobustPairwiseRelation, ...]:
    scenario_names = tuple(sorted(trajectory_samples))
    relations: list[RobustPairwiseRelation] = []
    for index, left_name in enumerate(scenario_names):
        for right_name in scenario_names[index + 1 :]:
            relations.append(
                RobustPairwiseRelation(
                    left_scenario=left_name,
                    right_scenario=right_name,
                    relation=_relation_from_samples(
                        trajectory_samples[left_name],
                        trajectory_samples[right_name],
                        tolerance_mm=tolerance_mm,
                    ),
                )
            )
    return tuple(relations)


def _maximal_scenarios(
    scenario_names: tuple[str, ...],
    pairwise_relations: tuple[RobustPairwiseRelation, ...],
) -> tuple[str, ...]:
    dominated: set[str] = set()
    for relation in pairwise_relations:
        if relation.relation == "left_dominates":
            dominated.add(relation.right_scenario)
        elif relation.relation == "right_dominates":
            dominated.add(relation.left_scenario)
    return tuple(name for name in scenario_names if name not in dominated)


def _scenario_summaries(
    trajectory_samples: dict[str, tuple[CounterfactualTrajectory, ...]],
    *,
    maximal_scenarios: tuple[str, ...],
) -> tuple[RobustScenarioSummary, ...]:
    summaries: list[RobustScenarioSummary] = []
    for scenario_name in sorted(trajectory_samples):
        samples = trajectory_samples[scenario_name]
        summaries.append(
            RobustScenarioSummary(
                scenario_name=scenario_name,
                min_final_axial_length_mm=min(item.final_axial_length_mm for item in samples),
                max_final_axial_length_mm=max(item.final_axial_length_mm for item in samples),
                min_final_spherical_equivalent_D=min(item.final_spherical_equivalent_D for item in samples),
                max_final_spherical_equivalent_D=max(item.final_spherical_equivalent_D for item in samples),
                robustly_maximal=scenario_name in maximal_scenarios,
            )
        )
    return tuple(summaries)


def run_robust_counterfactual_ranking(
    fit_result: SetValuedFitResult,
    *,
    horizon_months: int = 12,
    strategies: tuple[CounterfactualScenario, ...] = DEFAULT_COUNTERFACTUAL_STRATEGIES,
    tolerance_mm: float = 1e-9,
) -> RobustRankingResult:
    """Compute structural robust ranking from the admissible set by partial order."""

    if not fit_result.admissible_members:
        decision = decide_abstention(
            maximal_scenarios=(),
            pairwise_relations=(),
            base_low_confidence_reasons=fit_result.low_confidence_reasons,
            admissible_member_count=0,
            unsupported=True,
        )
        return RobustRankingResult(
            decision=decision,
            pairwise_relations=(),
            scenario_summaries=(),
        )

    basis = tuple(
        RobustCounterfactualBasis(
            child=member.child,
            last_state=member.last_state,
        )
        for member in fit_result.admissible_members
    )
    return run_robust_counterfactual_ranking_from_basis(
        basis=basis,
        population=fit_result.population,
        baseline_age_years=fit_result.last_visit_age_years,
        keratometry_D=fit_result.last_visit_keratometry_D,
        base_low_confidence_reasons=fit_result.low_confidence_reasons,
        admissible_member_count=len(fit_result.admissible_members),
        horizon_months=horizon_months,
        strategies=strategies,
        tolerance_mm=tolerance_mm,
    )


def run_robust_counterfactual_ranking_from_basis(
    *,
    basis: tuple[RobustCounterfactualBasis, ...],
    population: PopulationParams,
    baseline_age_years: float,
    keratometry_D: float,
    base_low_confidence_reasons: tuple[str, ...],
    admissible_member_count: int,
    horizon_months: int = 12,
    strategies: tuple[CounterfactualScenario, ...] = DEFAULT_COUNTERFACTUAL_STRATEGIES,
    tolerance_mm: float = 1e-9,
) -> RobustRankingResult:
    """Compute structural robust ranking from any finite basis of admissible states."""

    if not basis:
        decision = decide_abstention(
            maximal_scenarios=(),
            pairwise_relations=(),
            base_low_confidence_reasons=base_low_confidence_reasons,
            admissible_member_count=admissible_member_count,
            unsupported=True,
        )
        return RobustRankingResult(
            decision=decision,
            pairwise_relations=(),
            scenario_summaries=(),
        )

    trajectory_samples: dict[str, list[CounterfactualTrajectory]] = {scenario.name: [] for scenario in strategies}
    for member in basis:
        outputs = run_counterfactual_scenarios(
            initial_state=member.last_state,
            baseline_age_years=baseline_age_years,
            child=member.child,
            population=population,
            horizon_months=horizon_months,
            keratometry_D=keratometry_D,
            strategies=strategies,
        )
        for scenario_name, trajectory in outputs.items():
            trajectory_samples[scenario_name].append(trajectory)

    frozen_samples = {name: tuple(items) for name, items in trajectory_samples.items()}
    pairwise = robust_partial_order(frozen_samples, tolerance_mm=tolerance_mm)
    maximal = _maximal_scenarios(tuple(sorted(frozen_samples)), pairwise)
    decision = decide_abstention(
        maximal_scenarios=maximal,
        pairwise_relations=tuple(item.relation for item in pairwise),
        base_low_confidence_reasons=base_low_confidence_reasons,
        admissible_member_count=admissible_member_count,
    )
    return RobustRankingResult(
        decision=decision,
        pairwise_relations=pairwise,
        scenario_summaries=_scenario_summaries(frozen_samples, maximal_scenarios=maximal),
    )
