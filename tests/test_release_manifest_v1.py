from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MANIFEST_PATH = ROOT / "release" / "research_rc1_manifest.json"
CONFIG_PATH = ROOT / "config" / "paper2_acceptance_v1.json"
MATRIX_PATH = ROOT / "docs" / "implementation" / "V1_CERTIFICATION_MATRIX.md"
DECISION_PATH = ROOT / "docs" / "implementation" / "TAG_DECISION_v0.1.0-rc1.md"
MAKEFILE_PATH = ROOT / "Makefile"

EXPECTED_CRITERIA = {
    "canonical_documents_present",
    "test_v1_green",
    "e2e_green",
    "reporting_contracts_green",
    "clinical_input_contracts_green",
    "prior_provenance_green",
    "paper2_acceptance_harness_present",
    "paper2_thresholds_explicitly_blocked",
    "legacy_out_of_scope_of_v1_certification",
    "no_clinical_recommendation_automation_language_explicit",
}


def _load_json(path: Path) -> dict[str, object]:
    return json.loads(path.read_text(encoding="utf-8"))


def test_release_manifest_v1_is_complete_and_consistent() -> None:
    manifest = _load_json(MANIFEST_PATH)
    config = _load_json(CONFIG_PATH)
    matrix_text = MATRIX_PATH.read_text(encoding="utf-8")
    decision_text = DECISION_PATH.read_text(encoding="utf-8")
    makefile_text = MAKEFILE_PATH.read_text(encoding="utf-8")

    assert manifest["manifest_version"] == "research-rc1-manifest-v1"
    assert manifest["tag_candidate"] == "v0.1.0-rc1"
    assert manifest["certification_scope"] == "v1_only_internal_research"
    assert manifest["overall_decision"] == "ready_to_tag_internal_rc1"
    assert manifest["legacy_scope"] == "explicitly_out_of_scope_of_v1_certification"
    assert manifest["paper2_quantitative_threshold_status"] == "explicitly_blocked_not_omitted"

    criteria = manifest["criteria"]
    criteria_by_id = {item["criterion_id"]: item for item in criteria}
    assert set(criteria_by_id) == EXPECTED_CRITERIA
    assert all(item["status"] == "pass" for item in criteria)

    for path_str in manifest["required_canonical_documents"]:
        assert (ROOT / path_str).exists(), path_str

    for item in criteria:
        for path_str in item["evidence_paths"]:
            assert (ROOT / path_str).exists(), (item["criterion_id"], path_str)

    assert "certify-v1:" in makefile_text
    assert "$(MAKE) test-e2e" in makefile_text
    assert "$(MAKE) test-v1" in makefile_text
    assert "tests/test_release_manifest_v1.py" in makefile_text

    assert "`ready_to_tag_internal_rc1`" in decision_text
    assert "legacy" in decision_text.lower()
    assert "fuera del alcance" in decision_text.lower()
    assert "automatización de recomendación clínica" in decision_text.lower()

    assert "PASS" in matrix_text
    assert "legacy" in matrix_text.lower()
    assert "blocked" in matrix_text.lower()

    threshold_criterion = criteria_by_id["paper2_thresholds_explicitly_blocked"]
    assert "null" in threshold_criterion["summary"].lower() or "blocked" in threshold_criterion["summary"].lower()
    for metric_name, threshold in config["thresholds"].items():
        comparator = "min" if metric_name == "ranking_stability" else "max"
        assert threshold[comparator] is None
        assert threshold["scientific_status"] == "todo_blocking"

    no_automation = criteria_by_id["no_clinical_recommendation_automation_language_explicit"]
    assert no_automation["status"] == "pass"
    assert any("TAG_DECISION_v0.1.0-rc1.md" in path for path in no_automation["evidence_paths"])
