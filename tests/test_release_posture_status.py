from __future__ import annotations

from myopia_twin.governance import (
    blocker_status,
    context_of_use_entry,
    context_of_use_is_allowed,
    context_of_use_status,
    load_context_of_use_registry,
    load_release_posture_status,
    optional_research_layers_unblocked,
    remaining_p0_count,
)


def test_release_posture_status_freezes_no_remaining_p0_blockers() -> None:
    payload = load_release_posture_status()

    assert payload["contract_version"] == "release-posture-status-v1"
    assert remaining_p0_count() == 0
    assert payload["canonical_contract_cutover_status"] == "acceptable_shim_complete"
    assert payload["release_gates_status"] == "active"
    assert payload["pilot_qc_closure_status"] == "site_policy_and_starter_packet_closed_research_only"
    assert payload["paper2_release_bundle_status"] == "governed_bundle_present_contract_hardened"
    assert optional_research_layers_unblocked() is True


def test_rebaselined_blocker_statuses_match_expected_posture() -> None:
    assert blocker_status("B01")["status"] == "closed"
    assert blocker_status("B02")["current_severity"] == "P1"
    assert blocker_status("B03")["status"] == "closed_by_machine_readable_rebaseline"
    assert blocker_status("B04")["status"] == "closed_by_lineage_and_credibility_pack"
    assert blocker_status("B05")["status"] == "closed_for_repo_scope_with_local_execution_residual"
    assert blocker_status("B06")["status"] == "release_block_closed_compatibility_residual"
    assert blocker_status("B07")["status"] == "closed"


def test_context_of_use_registry_keeps_clinical_decision_support_blocked() -> None:
    registry = load_context_of_use_registry()

    assert registry["contract_version"] == "context-of-use-registry-v1"
    assert context_of_use_is_allowed("COU_THEORY_DISSEMINATION") is True
    assert context_of_use_status("COU_SYNTHETIC_BENCHMARK") == "allowed"
    assert context_of_use_status("COU_PILOT_DATA_INGESTION") == "partial"
    assert context_of_use_status("COU_INDIVIDUAL_RESEARCH_REPORT") == "partial"
    assert context_of_use_status("COU_CLINICAL_DECISION_SUPPORT") == "blocked"
    pilot = context_of_use_entry("COU_PILOT_DATA_INGESTION")
    assert "local_site_qualification_and_packet_instantiation_still_required" in pilot["remaining_blockers"]
    assert "no_adjudicated_canonical_pilot_freeze" in pilot["remaining_blockers"]
    cds = context_of_use_entry("COU_CLINICAL_DECISION_SUPPORT")
    assert cds["human_review_required"] is True
    assert "validated_care_readiness" in cds["blocked_claims"]
