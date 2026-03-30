from __future__ import annotations

from functools import lru_cache
import json
from pathlib import Path
from typing import Any

_REPO_ROOT = Path(__file__).resolve().parents[3]
RELEASE_GATE_REGISTRY_PATH = _REPO_ROOT / "data/contracts/release_gate_registry_v1.json"


def _load_registry_json() -> dict[str, Any]:
    return json.loads(RELEASE_GATE_REGISTRY_PATH.read_text(encoding="utf-8"))


@lru_cache(maxsize=1)
def load_release_gate_registry() -> dict[str, Any]:
    return _load_registry_json()


def _public_status_rules() -> dict[str, dict[str, Any]]:
    return dict(load_release_gate_registry()["public_output_statuses"])


def _individual_ranking_gate() -> dict[str, Any]:
    return dict(load_release_gate_registry()["individual_ranking_requirements"])


def data_quality_blockers() -> set[str]:
    return set(load_release_gate_registry()["data_quality_blockers"])


def blocked_reason_is_data_quality(reason: str | None) -> bool:
    return reason is not None and reason in data_quality_blockers()


def non_individual_regimes() -> set[str]:
    return set(load_release_gate_registry()["non_individual_regimes"])


def regime_supports_individual_ranking(regime: str) -> bool:
    return regime not in non_individual_regimes()


def mandatory_provenance_fields(scope: str) -> tuple[str, ...]:
    payload = load_release_gate_registry()["mandatory_provenance_fields"][scope]
    return tuple(str(item) for item in payload)


def paper2_release_requirements() -> dict[str, Any]:
    return dict(load_release_gate_registry()["paper2_artifact_release"])


def can_emit_individual_ranking(
    *,
    final_status: str,
    regime: str,
    fit_support_status: str | None,
    set_valued_support_status: str | None,
    robust_counterfactual_status: str | None,
    ranking_basis: str = "axial_length_primary",
) -> bool:
    gate = _individual_ranking_gate()
    return (
        final_status == gate["required_public_status"]
        and regime_supports_individual_ranking(regime)
        and fit_support_status == gate["required_fit_support_status"]
        and set_valued_support_status == gate["required_set_valued_support_status"]
        and robust_counterfactual_status == gate["required_robust_counterfactual_status"]
        and ranking_basis == gate["required_ranking_basis"]
    )


def determine_fit_public_status(
    *,
    supported_for_individual_fit: bool,
    regime: str,
    unsupported_reason: str | None,
    fit_support_status: str | None,
    set_valued_support_status: str | None,
    reasons: tuple[str, ...] = (),
) -> str:
    del regime

    if not supported_for_individual_fit:
        if blocked_reason_is_data_quality(unsupported_reason):
            return "data_quality_blocked"
        return "unsupported_for_individual_fit"

    if fit_support_status is None or set_valued_support_status is None:
        return "low_confidence"

    if fit_support_status == "supported" and set_valued_support_status == "supported":
        return "supported"

    if (
        (fit_support_status == "blocked" or set_valued_support_status == "blocked")
        and any(reason in data_quality_blockers() for reason in reasons)
    ):
        return "data_quality_blocked"

    return "low_confidence"


def determine_counterfactual_public_status(
    *,
    supported_for_individual_fit: bool,
    regime: str,
    unsupported_reason: str | None,
    fit_support_status: str | None,
    set_valued_support_status: str | None,
    robust_counterfactual_status: str | None,
    has_best_child: bool,
    reasons: tuple[str, ...] = (),
) -> str:
    if not supported_for_individual_fit:
        if blocked_reason_is_data_quality(unsupported_reason):
            return "data_quality_blocked"
        if not regime_supports_individual_ranking(regime):
            return "unsupported_for_individual_fit"
        return "unsupported_for_individual_fit"

    if fit_support_status is None or set_valued_support_status is None or not has_best_child:
        return "low_confidence"

    if can_emit_individual_ranking(
        final_status="supported",
        regime=regime,
        fit_support_status=fit_support_status,
        set_valued_support_status=set_valued_support_status,
        robust_counterfactual_status=robust_counterfactual_status,
    ):
        return "supported"

    if (
        (fit_support_status == "blocked" or set_valued_support_status == "blocked")
        and any(reason in data_quality_blockers() for reason in reasons)
    ):
        return "data_quality_blocked"

    return "low_confidence"
