from __future__ import annotations

import json
from pathlib import Path
import re
import subprocess
import sys


REPO_ROOT = Path(__file__).resolve().parents[1]


def _load_json(path: str) -> dict:
    return json.loads((REPO_ROOT / path).read_text(encoding="utf-8"))


def test_p1_submission_status_contract_tracks_candidate_frozen_point1_to_point8_closeout() -> None:
    payload = _load_json("data/contracts/p1_manuscript_submission_status_v1.json")

    assert payload["contract_version"] == "p1-manuscript-submission-status-v1"
    assert payload["status"] == "submission_freeze_candidate"
    assert payload["human_review_completed"] is True
    assert payload["submission_freeze_status"] == "candidate_frozen"
    assert payload["repo_local_human_review_ready"] is True
    assert payload["submission_freeze_candidate"] is True
    assert payload["external_submission_ready"] is False
    assert payload["proof_surface_editorially_frozen"] is True
    assert payload["proof_status_decision_closed"] is True
    assert payload["proof_residual_blockers"] == []
    assert payload["repo_facing_language_editorially_cleaned"] is True
    assert payload["point4_ready"] is True
    assert payload["final_editorial_submission_assembly_completed"] is True
    assert payload["submission_package_frozen"] is True
    assert payload["arxiv_source_bundle_clean"] is True
    assert payload["ancillary_selection_frozen"] is True
    assert payload["point5_ready"] is True
    assert payload["publication_ready_visuals_completed"] is True
    assert payload["figure_table_visual_freeze_completed"] is True
    assert payload["residual_visual_blockers"] == []
    assert payload["point6_ready"] is True
    assert payload["final_availability_wording_frozen"] is True
    assert payload["companion_statement_frozen"] is True
    assert payload["human_submission_decision_packet_ready"] is True
    assert (
        payload["availability_route_current"]
        == "pre_submission_holding_statement_pending_human_route_confirmation"
    )
    assert payload["point7_ready"] is True
    assert payload["explicit_software_license_frozen"] is True
    assert payload["software_license_spdx_id"] == "MIT"
    assert payload["point8_ready"] is True
    assert payload["main_text_repo_facing_residuals"] == [
        "Myopia Digital Twin",
        "version 0.1.0",
        "governed companion materials",
        "ancillary pack",
    ]
    assert payload["manuscript_status_line_synced"] is True
    assert payload["public_release_boundary_snapshot"]["archive_readiness_status"] == (
        "metadata_ready_not_archivable"
    )
    assert payload["public_release_boundary_snapshot"]["public_release_candidate_status"] == (
        "release_candidate_blocked"
    )
    assert payload["open_blockers"] == [
        "final_corresponding_author_signature_pending",
        "final_competing_interests_values_pending",
        "final_funding_values_pending",
        "final_ai_use_route_pending",
        "final_data_code_availability_route_pending",
        "public_repository_url_disclosure_decision_pending",
        "release_tag_disclosure_decision_pending",
        "portal_entry_confirmation_pending",
    ]
    assert payload["residual_external_public_release_blockers"] == [
        "missing_canonical_repository_url",
        "missing_doi_or_archive_identifier",
        "missing_manual_archive_route",
        "public_software_release_not_completed",
    ]
    assert payload["public_release_boundary_snapshot"]["license_frozen"] is True


def test_p1_submission_status_contract_stays_aligned_with_current_source_and_artifacts() -> None:
    payload = _load_json("data/contracts/p1_manuscript_submission_status_v1.json")
    main_source = (REPO_ROOT / "papers" / "paper1" / "p1_v2" / "P1_v2_main.tex").read_text(
        encoding="utf-8"
    )
    normalized_source = re.sub(r"\\texttt\{([^}]+)\}", r"\1", main_source)

    assert payload["current_source_status_line"] in normalized_source

    for relative_path in payload["supporting_artifacts"]:
        assert (REPO_ROOT / relative_path).exists(), relative_path


def test_p1_point1_preflight_passes_for_current_freeze_scope() -> None:
    completed = subprocess.run(
        [sys.executable, "papers/common/tools/preflight_submission_bundle.py", "p1"],
        cwd=REPO_ROOT,
        check=False,
        capture_output=True,
        text=True,
    )

    assert completed.returncode == 0, completed.stderr or completed.stdout
    assert "Result: PASS for P1" in completed.stdout


def test_p1_submission_bundle_builder_emits_curated_package() -> None:
    completed = subprocess.run(
        [sys.executable, "papers/common/tools/build_submission_bundle.py", "p1"],
        cwd=REPO_ROOT,
        check=False,
        capture_output=True,
        text=True,
    )

    assert completed.returncode == 0, completed.stderr or completed.stdout
    manifest_text = (REPO_ROOT / "papers" / "paper1" / "submission_bundle" / "MANIFEST.md").read_text(
        encoding="utf-8"
    )
    file_list_text = (
        REPO_ROOT / "papers" / "paper1" / "submission_bundle" / "FILE_LIST.txt"
    ).read_text(encoding="utf-8")

    assert "main_submission/P1_v2_main.pdf" in manifest_text
    assert "editorial_inputs/P1_PORTAL_UPLOAD_MAP.md" in manifest_text
    assert "audit/P1_FINAL_EDITORIAL_SUBMISSION_ASSEMBLY_v1.md" in manifest_text
    assert "audit/P1_PUBLICATION_READY_VISUAL_AUDIT_v1.md" in manifest_text
    assert "audit/P1_VISUAL_EDITORIAL_DECISION_v1.md" in manifest_text
    assert "audit/P1_FINAL_AVAILABILITY_AUDIT_v1.md" in manifest_text
    assert "audit/P1_FINAL_AVAILABILITY_DECISION_v1.md" in manifest_text
    assert "audit/P1_v2_inventory.json" in manifest_text
    assert "editorial_inputs/P1_HUMAN_SUBMISSION_DECISION_PACKET_v1.md" in manifest_text
    assert "journal_figures/P1_v2_Fig01_Backbone_Model.svg" in manifest_text
    assert "journal_figures/P1_v2_Fig04_Companion_And_Availability_Boundary.svg" in manifest_text
    assert "release_manifests/p1_v2_arxiv_manifest.json" in manifest_text
    assert "release_manifests/p1_ancillary_manifest.json" in manifest_text
    assert "main_submission/P1_v2_main.pdf <- papers/paper1/p1_v2/P1_v2_main.pdf" in file_list_text
    assert (
        "journal_figures/P1_v2_Fig01_Backbone_Model.svg <- "
        "figures/p1_v2/P1_v2_Fig01_Backbone_Model.svg"
    ) in file_list_text
    assert not (REPO_ROOT / "papers" / "paper1" / "submission_bundle" / "P1_MASTER.md").exists()
    assert not (REPO_ROOT / "papers" / "paper1" / "submission_bundle" / "common").exists()
