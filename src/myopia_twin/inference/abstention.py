from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from myopia_twin.inference.confidence import FitSupport
from myopia_twin.inference.profile_boxes import FeasibleBoxes

DecisionStatus = Literal["evaluable", "gray_zone", "abstain"]
PairwiseRelationName = Literal["left_dominates", "right_dominates", "tie", "incomparable"]
FitSupportStatus = Literal["supported", "low_confidence", "blocked"]


@dataclass(frozen=True)
class AbstentionDecision:
    status: DecisionStatus
    reasons: tuple[str, ...]
    maximal_scenarios: tuple[str, ...]
    incomparable_pair_count: int


@dataclass(frozen=True)
class FitSupportDecision:
    status: FitSupportStatus
    reasons: tuple[str, ...]
    profile_class: str | None


def decide_abstention(
    *,
    maximal_scenarios: tuple[str, ...],
    pairwise_relations: tuple[PairwiseRelationName, ...],
    base_low_confidence_reasons: tuple[str, ...] = (),
    admissible_member_count: int,
    unsupported: bool = False,
) -> AbstentionDecision:
    """Return evaluable, gray-zone, or abstain status for robust ranking."""

    reasons = set(base_low_confidence_reasons)
    incomparable_pair_count = sum(1 for relation in pairwise_relations if relation == "incomparable")

    if unsupported or admissible_member_count <= 0:
        reasons.add("no_admissible_counterfactual_support")
        return AbstentionDecision(
            status="abstain",
            reasons=tuple(sorted(reasons)),
            maximal_scenarios=(),
            incomparable_pair_count=incomparable_pair_count,
        )

    if len(maximal_scenarios) > 1:
        reasons.add("multiple_robustly_maximal_scenarios")
    if incomparable_pair_count > 0:
        reasons.add("ranking_partial_order_incomplete")

    status: DecisionStatus = "evaluable"
    if {"multiple_robustly_maximal_scenarios", "ranking_partial_order_incomplete"}.intersection(reasons):
        status = "gray_zone"

    return AbstentionDecision(
        status=status,
        reasons=tuple(sorted(reasons)),
        maximal_scenarios=maximal_scenarios,
        incomparable_pair_count=incomparable_pair_count,
    )


def decide_fit_support_status(
    *,
    support: FitSupport,
    feasible_boxes: FeasibleBoxes | None,
    identifiability_warnings: tuple[str, ...] = (),
    provenance_warnings: tuple[str, ...] = (),
    low_confidence_reasons: tuple[str, ...] = (),
    blocked_reasons: tuple[str, ...] = (),
) -> FitSupportDecision:
    del support

    reasons = set(identifiability_warnings)
    reasons.update(provenance_warnings)
    reasons.update(low_confidence_reasons)
    reasons.update(blocked_reasons)

    if feasible_boxes is None or feasible_boxes.profile_class == "unsupported" or blocked_reasons:
        reasons.add("fit_abstained")
        return FitSupportDecision(
            status="blocked",
            reasons=tuple(sorted(reasons)),
            profile_class=None if feasible_boxes is None else feasible_boxes.profile_class,
        )

    if feasible_boxes.profile_class != "contracted_point":
        reasons.add(f"profile_class_{feasible_boxes.profile_class}")

    if reasons:
        return FitSupportDecision(
            status="low_confidence",
            reasons=tuple(sorted(reasons)),
            profile_class=feasible_boxes.profile_class,
        )

    return FitSupportDecision(
        status="supported",
        reasons=(),
        profile_class=feasible_boxes.profile_class,
    )
