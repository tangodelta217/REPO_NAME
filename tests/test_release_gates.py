from __future__ import annotations

from myopia_twin.governance.release_gates import (
    RELEASE_GATE_REGISTRY_PATH,
    blocked_reason_is_data_quality,
    can_emit_individual_ranking,
    data_quality_blockers,
    determine_counterfactual_public_status,
    determine_fit_public_status,
    load_release_gate_registry,
    mandatory_provenance_fields,
    paper2_release_requirements,
    regime_supports_individual_ranking,
)
from myopia_twin.paper2.release_builder import RELEASE_CONTRACT_ID, RELEASE_CONTRACT_VERSION


def test_release_gate_registry_loads_and_exposes_required_sections() -> None:
    payload = load_release_gate_registry()
    assert RELEASE_GATE_REGISTRY_PATH.exists()
    assert payload["contract_version"] == "release-gate-registry-v1"
    assert set(payload["public_output_statuses"]) == {
        "supported",
        "low_confidence",
        "unsupported_for_individual_fit",
        "data_quality_blocked",
    }
    assert mandatory_provenance_fields("prior_traceability_entry") == (
        "parameter_name",
        "json_pointer",
        "units",
        "truth_status",
        "why_frozen_now",
        "uncertainty_note",
    )


def test_individual_ranking_gate_respects_regime_and_support_requirements() -> None:
    assert not regime_supports_individual_ranking("A")
    assert not regime_supports_individual_ranking("B")
    assert regime_supports_individual_ranking("D")

    assert can_emit_individual_ranking(
        final_status="supported",
        regime="D",
        fit_support_status="supported",
        set_valued_support_status="supported",
        robust_counterfactual_status="evaluable",
    )
    assert not can_emit_individual_ranking(
        final_status="low_confidence",
        regime="D",
        fit_support_status="supported",
        set_valued_support_status="supported",
        robust_counterfactual_status="evaluable",
    )
    assert not can_emit_individual_ranking(
        final_status="supported",
        regime="A",
        fit_support_status="supported",
        set_valued_support_status="supported",
        robust_counterfactual_status="evaluable",
    )


def test_fit_and_counterfactual_public_statuses_preserve_blocks_and_abstention() -> None:
    assert blocked_reason_is_data_quality("cycloplegia_incomplete")
    assert "washout_incomplete" in data_quality_blockers()
    assert not blocked_reason_is_data_quality("regime_a_refraction_only")

    assert determine_fit_public_status(
        supported_for_individual_fit=False,
        regime="A",
        unsupported_reason="cycloplegia_incomplete",
        fit_support_status=None,
        set_valued_support_status=None,
    ) == "data_quality_blocked"
    assert determine_fit_public_status(
        supported_for_individual_fit=False,
        regime="A",
        unsupported_reason="regime_a_refraction_only",
        fit_support_status=None,
        set_valued_support_status=None,
    ) == "unsupported_for_individual_fit"
    assert determine_fit_public_status(
        supported_for_individual_fit=True,
        regime="D",
        unsupported_reason=None,
        fit_support_status="supported",
        set_valued_support_status="supported",
    ) == "supported"
    assert determine_fit_public_status(
        supported_for_individual_fit=True,
        regime="D",
        unsupported_reason=None,
        fit_support_status="blocked",
        set_valued_support_status="blocked",
        reasons=("washout_incomplete",),
    ) == "data_quality_blocked"

    assert determine_counterfactual_public_status(
        supported_for_individual_fit=True,
        regime="D",
        unsupported_reason=None,
        fit_support_status="supported",
        set_valued_support_status="supported",
        robust_counterfactual_status="evaluable",
        has_best_child=True,
    ) == "supported"
    assert determine_counterfactual_public_status(
        supported_for_individual_fit=True,
        regime="D",
        unsupported_reason=None,
        fit_support_status="supported",
        set_valued_support_status="low_confidence",
        robust_counterfactual_status="gray_zone",
        has_best_child=True,
    ) == "low_confidence"
    assert determine_counterfactual_public_status(
        supported_for_individual_fit=False,
        regime="A",
        unsupported_reason="regime_a_refraction_only",
        fit_support_status=None,
        set_valued_support_status=None,
        robust_counterfactual_status=None,
        has_best_child=False,
    ) == "unsupported_for_individual_fit"


def test_paper2_release_requirements_match_runtime_contracts() -> None:
    requirements = paper2_release_requirements()
    assert requirements["release_contract_id"] == RELEASE_CONTRACT_ID
    assert requirements["release_contract_version"] == RELEASE_CONTRACT_VERSION
    assert requirements["required_warning"] == (
        "research_use_only_unapproved_pending_governance_not_validated_for_care"
    )
    assert requirements["legacy_flat_fallback_release_eligible"] is False
