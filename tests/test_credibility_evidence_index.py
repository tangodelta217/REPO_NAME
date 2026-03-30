from __future__ import annotations

from pathlib import Path

from myopia_twin.governance import (
    CREDIBILITY_EVIDENCE_INDEX_PATH,
    context_of_use_entry,
    get_credibility_evidence_entry,
    load_credibility_evidence_index,
    load_credibility_evidence_index_json,
    required_credibility_evidence_fields,
)


_REPO_ROOT = Path(__file__).resolve().parents[1]


def _assert_repo_paths_exist(paths: tuple[str, ...] | list[str]) -> None:
    for value in paths:
        assert (_REPO_ROOT / value).exists(), value


def test_credibility_evidence_index_loads_and_exposes_required_entries() -> None:
    payload = load_credibility_evidence_index_json()
    index = load_credibility_evidence_index()

    assert CREDIBILITY_EVIDENCE_INDEX_PATH.exists()
    assert payload["contract_version"] == "credibility-evidence-index-v1"
    assert index.release_scope == "internal_research_v1_non_clinical"
    assert index.last_verified_by_prompt == "P020_GOVERNANCE_REBASELINE_AFTER_P018"
    assert required_credibility_evidence_fields() == (
        "item_id",
        "category",
        "scope",
        "status",
        "supporting_artifacts",
        "supporting_tests",
        "machine_readable_sources",
        "human_readable_sources",
        "blocked_claims",
        "known_residuals",
        "last_verified_by_prompt",
        "next_recommended_action",
    )

    expected_item_ids = {
        "POSTURE_INTERNAL_RESEARCH_V1_NON_CLINICAL",
        "COU_THEORY_DISSEMINATION",
        "COU_SYNTHETIC_BENCHMARK",
        "COU_PILOT_DATA_INGESTION",
        "COU_INDIVIDUAL_RESEARCH_REPORT",
        "COU_CLINICAL_DECISION_SUPPORT",
        "GATE_PUBLIC_OUTPUT_STATUS_SURFACE",
        "GATE_INDIVIDUAL_RANKING_SUPPORT_GATE",
        "GATE_PAPER2_ARTIFACT_RELEASE",
        "GATE_LOCAL_RELEASE_RUNNER",
        "BUNDLE_RELEASE_PAPER2_ACCEPTANCE_PACKAGE",
        "BUNDLE_RELEASE_PAPER2_SYNTHETIC_BUNDLE",
        "PRIOR_FAMILY_REFERENCE_AND_NOMINAL",
        "PRIOR_FAMILY_TREATMENT_SIGNATURES",
        "PRIOR_FAMILY_CHILD_PARAMETER_BOX",
        "PRIOR_FAMILY_SENSITIVITY_LIBRARY",
        "PRIOR_FAMILY_RUNTIME_CLOSURE_TERMS",
        "POLICY_PILOT_MEASUREMENT_PROTOCOL",
        "POLICY_DEVICE_HARMONIZATION",
        "POLICY_ORTHO_K_WASHOUT_CANONICALITY",
        "NOCLAIM_CLINICAL_VALIDATION_OR_READINESS",
        "NOCLAIM_CLINICALLY_SETTLED_THERAPEUTIC_RANKING",
    }
    assert {entry.item_id for entry in index.entries} == expected_item_ids


def test_credibility_evidence_entries_have_required_fields_and_existing_sources() -> None:
    required = set(required_credibility_evidence_fields())
    payload = load_credibility_evidence_index_json()

    for entry in payload["entries"]:
        assert required.issubset(entry), entry["item_id"]
        assert entry["status"]
        assert entry["supporting_artifacts"]
        assert entry["supporting_tests"]
        assert entry["machine_readable_sources"]
        assert entry["human_readable_sources"]
        assert entry["last_verified_by_prompt"]
        assert entry["next_recommended_action"]
        _assert_repo_paths_exist(entry["supporting_artifacts"])
        _assert_repo_paths_exist(entry["supporting_tests"])
        _assert_repo_paths_exist(entry["machine_readable_sources"])
        _assert_repo_paths_exist(entry["human_readable_sources"])


def test_context_of_use_entries_match_machine_readable_registry() -> None:
    cou_ids = (
        "COU_THEORY_DISSEMINATION",
        "COU_SYNTHETIC_BENCHMARK",
        "COU_PILOT_DATA_INGESTION",
        "COU_INDIVIDUAL_RESEARCH_REPORT",
        "COU_CLINICAL_DECISION_SUPPORT",
    )
    for item_id in cou_ids:
        evidence_entry = get_credibility_evidence_entry(item_id)
        registry_entry = context_of_use_entry(item_id)
        assert evidence_entry.status == registry_entry["status"]
        assert set(evidence_entry.blocked_claims) == set(registry_entry["blocked_claims"])
        assert set(evidence_entry.known_residuals) == set(registry_entry["remaining_blockers"])


def test_rebaselined_posture_and_pilot_policy_entries_reflect_post_p018_state() -> None:
    posture = get_credibility_evidence_entry("POSTURE_INTERNAL_RESEARCH_V1_NON_CLINICAL")
    pilot = get_credibility_evidence_entry("COU_PILOT_DATA_INGESTION")
    harmonization = get_credibility_evidence_entry("POLICY_DEVICE_HARMONIZATION")

    assert "B02_legacy_release_doc_language_still_needs_isolation" in posture.known_residuals
    assert "B06_paper2_compatibility_residual" in posture.known_residuals
    assert not any(residual.startswith("B04_") for residual in posture.known_residuals)
    assert not any(residual.startswith("B05_") for residual in posture.known_residuals)

    assert pilot.status == "partial"
    assert "local_site_qualification_and_packet_instantiation_still_required" in pilot.known_residuals
    assert "no_adjudicated_canonical_pilot_freeze" in pilot.known_residuals

    assert (
        harmonization.status
        == "active_machine_readable_qualification_and_harmonization_policy"
    )
    assert harmonization.known_residuals == ()


def test_clinical_decision_support_remains_blocked_and_no_claim_boundaries_reference_runtime_surfaces() -> None:
    cds = get_credibility_evidence_entry("COU_CLINICAL_DECISION_SUPPORT")
    assert cds.status == "blocked"
    assert "validated_care_readiness" in cds.blocked_claims

    readiness = get_credibility_evidence_entry("NOCLAIM_CLINICAL_VALIDATION_OR_READINESS")
    ranking = get_credibility_evidence_entry("NOCLAIM_CLINICALLY_SETTLED_THERAPEUTIC_RANKING")

    assert "src/myopia_twin/reporting/output_contract.py" in readiness.supporting_artifacts
    assert "docs/paper1/PAPER1_CLAIMS_LEDGER_v1.md" in readiness.human_readable_sources
    assert "absolute_clinical_efficacy_claims" in ranking.blocked_claims
    assert "src/myopia_twin/reporting/output_contract.py" in ranking.supporting_artifacts


def test_prior_and_bundle_entries_reference_expected_contract_surfaces() -> None:
    prior_runtime = get_credibility_evidence_entry("PRIOR_FAMILY_RUNTIME_CLOSURE_TERMS")
    assert prior_runtime.machine_readable_sources == (
        "data/priors/frozen_runtime_terms_v1_lineage.json",
    )

    acceptance_bundle = get_credibility_evidence_entry("BUNDLE_RELEASE_PAPER2_ACCEPTANCE_PACKAGE")
    assert (
        "src/myopia_twin/paper2/schemas/releases/paper2_release.schema.json"
        in acceptance_bundle.machine_readable_sources
    )

    synthetic_bundle = get_credibility_evidence_entry("BUNDLE_RELEASE_PAPER2_SYNTHETIC_BUNDLE")
    assert "data/schemas/paper2_release_bundle.schema.json" in synthetic_bundle.machine_readable_sources
