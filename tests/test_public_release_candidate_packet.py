from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys


REPO_ROOT = Path(__file__).resolve().parents[1]


def test_public_release_candidate_contract_is_honestly_blocked_by_external_publication_facts() -> None:
    payload = json.loads(
        (REPO_ROOT / "data" / "contracts" / "public_release_candidate_status_v1.json").read_text(
            encoding="utf-8"
        )
    )

    assert payload["contract_version"] == "public-release-candidate-status-v1"
    assert payload["status"] == "release_candidate_blocked"
    assert payload["archive_readiness_dependency"]["source_status"] == "metadata_ready_not_archivable"
    assert payload["software_metadata_status"]["license_present"] is True
    assert payload["software_metadata_status"]["license_spdx_id"] == "MIT"
    assert payload["software_metadata_status"]["canonical_repo_url_present"] is False
    assert "clinical_decision_support" in payload["blocked_claims"]
    assert "validated_multimodal_raw_translator" in payload["blocked_claims"]
    assert "software_license_already_fixed" not in payload["blocked_claims"]
    assert "missing_explicit_software_license" not in payload["residual_blockers"]
    assert "missing_canonical_repository_url" in payload["residual_blockers"]


def test_public_release_candidate_contract_references_required_packet_surfaces() -> None:
    payload = json.loads(
        (REPO_ROOT / "data" / "contracts" / "public_release_candidate_status_v1.json").read_text(
            encoding="utf-8"
        )
    )

    for required in (
        "LICENSE",
        "CITATION.cff",
        "codemeta.json",
        "docs/implementation/CREDIBILITY_EVIDENCE_PACK_v1.md",
        "docs/implementation/RELEASE_POSTURE_REBASELINE_v2.md",
        "docs/implementation/PAPER2_BUNDLE_CONTRACT_v1.md",
        "docs/implementation/PAPER2_ROCRATE_PROFILE_v1.md",
        "docs/clinical/SITE_DEVICE_QUALIFICATION_v1.md",
        "docs/implementation/MULTIMODAL_TRANSLATOR_GATE_SUPERSESSION_v2.md",
        "data/contracts/multimodal_translator_gate_status_v2.json",
    ):
        assert required in payload["supporting_artifacts"]


def test_public_release_candidate_builder_script_emits_packet_manifest(tmp_path: Path) -> None:
    completed = subprocess.run(
        [
            sys.executable,
            "scripts/build_public_release_candidate_packet.py",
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
    assert stdout_payload["status"] == "release_candidate_blocked"
    packet_path = Path(stdout_payload["packet_manifest_path"])
    payload = json.loads(packet_path.read_text(encoding="utf-8"))

    assert payload["contract_version"] == "public-release-candidate-packet-v1"
    assert payload["status"] == "release_candidate_blocked"
    assert any(item["section_id"] == "software_metadata" for item in payload["included_sections"])
    assert any(item["section_id"] == "multimodal_bounded_surface" for item in payload["included_sections"])
    assert "clinical_decision_support" in payload["blocked_claims"]
    assert "canonical_software_archive_release" in payload["do_not_publish_yet_as_final_public_release"]


def test_public_release_candidate_doc_states_blocked_status_and_no_claim_boundary() -> None:
    text = (REPO_ROOT / "docs" / "implementation" / "PUBLIC_RELEASE_CANDIDATE_PACKET_v1.md").read_text(
        encoding="utf-8"
    ).lower()

    assert "release_candidate_blocked" in text
    assert "mit" in text
    assert "clinical decision support" in text
    assert "validated multimodal translator" in text
