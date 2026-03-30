from __future__ import annotations

from pathlib import Path

from myopia_twin.governance import (
    P1_CLAIM_CROSSWALK_PATH,
    context_of_use_entry,
    get_p1_claim_crosswalk_entry,
    load_p1_claim_crosswalk,
    load_p1_claim_crosswalk_json,
    required_p1_claim_crosswalk_fields,
)


_REPO_ROOT = Path(__file__).resolve().parents[1]


def _assert_repo_paths_exist(paths: tuple[str, ...] | list[str]) -> None:
    for value in paths:
        assert (_REPO_ROOT / value).exists(), value


def test_p1_claim_crosswalk_loads_expected_surface_and_required_entries() -> None:
    payload = load_p1_claim_crosswalk_json()
    crosswalk = load_p1_claim_crosswalk()

    assert P1_CLAIM_CROSSWALK_PATH.exists()
    assert payload["contract_version"] == "p1-claim-crosswalk-v1"
    assert crosswalk.paper_source == "preprints/arxiv_p1/P1_ARXIV_MAIN.md"
    assert crosswalk.last_verified_by_prompt == "P032_P1_CLAIM_ARTIFACT_TEST_CROSSWALK"
    assert required_p1_claim_crosswalk_fields() == (
        "claim_id",
        "category",
        "paper_section_or_table",
        "truth_status",
        "repo_artifacts",
        "runtime_enforcement",
        "supporting_tests",
        "residual_risks",
        "manuscript_language_to_keep",
        "manuscript_language_to_avoid",
    )
    assert {entry.claim_id for entry in crosswalk.items} == {
        "P1_CORE_DETERMINISTIC_THREE_STATE_SYSTEM",
        "P1_AL_PRIMARY_SER_SECONDARY",
        "P1_PROVENANCE_AWARE_OBSERVATION",
        "P1_SET_VALUED_INFERENCE_UNDER_NON_UNIQUENESS",
        "P1_ABSTENTION_WHEN_SUPPORT_IS_INADEQUATE",
        "P1_ORTHOK_DIRECT_OPTICAL_CHANNEL",
        "P1_MULTIMODAL_AS_RESTRICTION_NOT_DYNAMICS",
        "P1_LOW_DIMENSIONAL_MECHANISTIC_FORMULATION_UNDER_SPARSE_DATA",
        "P1_NO_CLINICAL_READINESS",
        "P1_NO_CAUSAL_RANKING",
        "P1_NO_THERAPEUTIC_SUPERIORITY",
        "P1_NO_UNIVERSAL_TRANSPORTABILITY",
    }


def test_crosswalk_entries_have_existing_sources_and_complete_fields() -> None:
    required = set(required_p1_claim_crosswalk_fields())
    payload = load_p1_claim_crosswalk_json()

    for entry in payload["items"]:
        assert required.issubset(entry), entry["claim_id"]
        assert entry["paper_section_or_table"]
        assert entry["truth_status"]
        assert entry["repo_artifacts"]
        assert entry["runtime_enforcement"]
        assert entry["supporting_tests"]
        assert entry["residual_risks"]
        assert entry["manuscript_language_to_keep"]
        assert entry["manuscript_language_to_avoid"]
        _assert_repo_paths_exist(entry["repo_artifacts"])
        _assert_repo_paths_exist(entry["runtime_enforcement"])
        _assert_repo_paths_exist(entry["supporting_tests"])


def test_claim_strengths_and_no_claim_boundaries_match_repo_posture() -> None:
    core = get_p1_claim_crosswalk_entry("P1_CORE_DETERMINISTIC_THREE_STATE_SYSTEM")
    endpoint = get_p1_claim_crosswalk_entry("P1_AL_PRIMARY_SER_SECONDARY")
    sparse = get_p1_claim_crosswalk_entry("P1_LOW_DIMENSIONAL_MECHANISTIC_FORMULATION_UNDER_SPARSE_DATA")
    readiness = get_p1_claim_crosswalk_entry("P1_NO_CLINICAL_READINESS")
    transportability = get_p1_claim_crosswalk_entry("P1_NO_UNIVERSAL_TRANSPORTABILITY")

    assert core.truth_status == "design_choice"
    assert endpoint.truth_status == "established_evidence"
    assert sparse.truth_status == "working_hypothesis"
    assert readiness.truth_status == "enforced_no_claim"
    assert transportability.truth_status == "enforced_no_claim"
    assert "validated care readiness" not in readiness.manuscript_language_to_keep


def test_crosswalk_no_claims_align_with_context_of_use_boundaries() -> None:
    readiness = get_p1_claim_crosswalk_entry("P1_NO_CLINICAL_READINESS")
    causal = get_p1_claim_crosswalk_entry("P1_NO_CAUSAL_RANKING")
    transportability = get_p1_claim_crosswalk_entry("P1_NO_UNIVERSAL_TRANSPORTABILITY")

    cds = context_of_use_entry("COU_CLINICAL_DECISION_SUPPORT")
    pilot = context_of_use_entry("COU_PILOT_DATA_INGESTION")

    assert cds["status"] == "blocked"
    assert "validated_care_readiness" in cds["blocked_claims"]
    assert "data/contracts/context_of_use_registry_v1.json" in readiness.runtime_enforcement
    assert "src/myopia_twin/reporting/output_contract.py" in causal.runtime_enforcement
    assert pilot["status"] == "partial"
    assert "no_adjudicated_canonical_pilot_freeze" in pilot["remaining_blockers"]
    assert any("transportability" in risk for risk in transportability.residual_risks)
