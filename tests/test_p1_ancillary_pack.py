from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys


REPO_ROOT = Path(__file__).resolve().parents[1]


def test_p1_artifact_index_covers_required_companion_surfaces() -> None:
    payload = json.loads(
        (REPO_ROOT / "data" / "contracts" / "p1_artifact_index_v1.json").read_text(encoding="utf-8")
    )
    included = {item["artifact_id"]: item for item in payload["included_artifacts"]}
    excluded = {item["artifact_id"]: item for item in payload["excluded_artifacts"]}

    assert payload["contract_version"] == "p1-artifact-index-v1"
    assert payload["paper_id"] == "P1"
    for required in (
        "P1_THEORY_BACKBONE",
        "P1_CLAIMS_LEDGER",
        "SOFTWARE_METADATA_PACK",
        "CREDIBILITY_EVIDENCE_PACK",
        "RELEASE_POSTURE",
        "CONTEXT_OF_USE_REGISTRY",
        "PRIOR_LINEAGE_POPULATION",
        "PRIOR_LINEAGE_RUNTIME_TERMS",
        "PAPER2_BUNDLE_CONTRACT",
        "PAPER2_ROCRATE_PROFILE",
        "SITE_DEVICE_QUALIFICATION",
        "MULTIMODAL_GATE_V2",
        "MULTIMODAL_TRANSLATOR_EVAL_PROTOCOL",
    ):
        assert required in included
    assert "PUBLIC_RELEASE_CANDIDATE_PACKET" in excluded
    assert "LEGACY_RC1_MANIFEST" in excluded
    assert "PILOT_SITE_STARTER_PACKET" in excluded
    assert "PILOT_SITE_OPENING_CHECKLIST" in excluded
    assert "clinical_decision_support" in payload["blocked_claims"]


def test_p1_ancillary_builder_copies_included_artifacts_and_writes_manifest(tmp_path: Path) -> None:
    completed = subprocess.run(
        [
            sys.executable,
            "scripts/build_p1_ancillary_pack.py",
            "--output-dir",
            str(tmp_path),
        ],
        cwd=REPO_ROOT,
        check=False,
        capture_output=True,
        text=True,
    )

    assert completed.returncode == 0, completed.stderr or completed.stdout
    stdout_payload = json.loads(completed.stdout)
    manifest_path = Path(stdout_payload["manifest_path"])
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

    assert manifest["contract_version"] == "p1-ancillary-manifest-v1"
    assert manifest["included_artifact_count"] >= 20
    assert any(item["artifact_id"] == "P1_CLAIMS_LEDGER" for item in manifest["copied_artifacts"])
    assert (tmp_path / "contents" / "docs" / "paper1" / "PAPER1_CLAIMS_LEDGER_v1.md").exists()
    assert (tmp_path / "contents" / "CITATION.cff").exists()


def test_p1_pack_doc_explains_inclusions_and_exclusions() -> None:
    text = (REPO_ROOT / "docs" / "research" / "P1_ARTIFACT_PACK_v1.md").read_text(encoding="utf-8").lower()

    assert "what enters the pack" in text
    assert "what stays out" in text
    assert "research-only" in text


def test_p1_manifest_example_matches_current_manifest_shape() -> None:
    payload = json.loads(
        (REPO_ROOT / "examples" / "p1_ancillary_manifest_example.json").read_text(encoding="utf-8")
    )

    assert payload["contract_version"] == "p1-ancillary-manifest-v1"
    assert "copied_artifacts" in payload
    assert "excluded_artifacts" in payload
