from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
from typing import Any


REPO_ROOT = Path(__file__).resolve().parents[1]
RC_STATUS_PATH = REPO_ROOT / "data" / "contracts" / "public_release_candidate_status_v1.json"
ARCHIVE_STATUS_PATH = REPO_ROOT / "data" / "contracts" / "archive_readiness_status_v1.json"
RELEASE_POSTURE_PATH = REPO_ROOT / "data" / "contracts" / "release_posture_status_v1.json"
EVIDENCE_INDEX_PATH = REPO_ROOT / "data" / "contracts" / "credibility_evidence_index_v1.json"
PAPER2_CONFORMANCE_PATH = REPO_ROOT / "data" / "contracts" / "paper2_release_surface_conformance_v1.json"
MULTIMODAL_GATE_PATH = REPO_ROOT / "data" / "contracts" / "multimodal_translator_gate_status_v2.json"

DEFAULT_OUTPUT_DIR = REPO_ROOT / "artifacts" / "public_release_candidate_packet"
PACKET_MANIFEST_FILENAME = "public_release_candidate_packet.json"
REPOSITORY_PLACEHOLDER = "HUMAN_INPUT_REQUIRED_REPOSITORY_URL"


def _read_json(path: Path) -> dict[str, Any]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError(f"json_payload_invalid:not_object:{path}")
    return payload


def _utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _has_explicit_license() -> bool:
    return any(path.is_file() for path in REPO_ROOT.glob("LICENSE*"))


def build_public_release_candidate_status() -> dict[str, Any]:
    archive_status = _read_json(ARCHIVE_STATUS_PATH)
    posture = _read_json(RELEASE_POSTURE_PATH)
    multimodal_gate = _read_json(MULTIMODAL_GATE_PATH)
    citation_text = (REPO_ROOT / "CITATION.cff").read_text(encoding="utf-8")
    codemeta = _read_json(REPO_ROOT / "codemeta.json")
    credibility = _read_json(EVIDENCE_INDEX_PATH)
    conformance = _read_json(PAPER2_CONFORMANCE_PATH)

    license_present = _has_explicit_license()
    canonical_repo_url_present = REPOSITORY_PLACEHOLDER not in citation_text and (
        codemeta.get("codeRepository") != REPOSITORY_PLACEHOLDER
    )

    if posture["release_scope"] != "internal_research_v1_non_clinical":
        status = "release_candidate_blocked"
        reason = "Release posture drift detected: release scope is no longer the governed internal non-clinical research scope."
    elif archive_status["status"] == "doi_ready_pending_manual_archive_step":
        status = "release_candidate_ready_pending_manual_archive_step"
        reason = "Archive metadata is ready and only the manual archive step remains before DOI backfill."
    elif archive_status["status"] == "archive_ready_no_doi":
        status = "release_candidate_ready_no_doi"
        reason = "The repo is public-release-candidate ready without DOI, but a DOI has not yet been assigned."
    else:
        status = "release_candidate_blocked"
        reason = (
            "The repo already has a coherent research-only public packet surface and now has an explicit MIT "
            "software license, but it still lacks a fixed canonical repository URL and a fixed manual archive route. "
            "Those remaining external publication facts still block an honest "
            "public software release candidate even though technical governance and companion artifacts are already packet-ready."
        )

    return {
        "contract_version": "public-release-candidate-status-v1",
        "evaluated_on": archive_status["evaluated_on"],
        "status_vocabulary": [
            "release_candidate_blocked",
            "release_candidate_ready_no_doi",
            "release_candidate_ready_pending_manual_archive_step",
        ],
        "status": status,
        "status_reason": reason,
        "release_scope": posture["release_scope"],
        "archive_readiness_dependency": {
            "source_contract_version": archive_status["contract_version"],
            "source_status": archive_status["status"],
            "dependency_reading": (
                "archive_readiness_sufficient_for_public_rc"
                if status != "release_candidate_blocked"
                else "archive_readiness_not_yet_sufficient_for_public_rc"
            ),
        },
        "software_metadata_status": {
            "version_consistent": archive_status["software_identity"]["version_consistent"],
            "citation_cff_consistent_with_codemeta": archive_status["metadata_consistency"][
                "citation_cff_consistent_with_codemeta"
            ],
            "license_present": license_present,
            "license_spdx_id": "MIT" if license_present else None,
            "canonical_repo_url_present": canonical_repo_url_present,
        },
        "public_packet_surfaces_ready": {
            "software_metadata_pack_present": (REPO_ROOT / "docs" / "implementation" / "RESEARCH_SOFTWARE_METADATA_PACK_v1.md").exists(),
            "credibility_evidence_pack_present": (REPO_ROOT / "docs" / "implementation" / "CREDIBILITY_EVIDENCE_PACK_v1.md").exists(),
            "release_posture_present": (REPO_ROOT / "docs" / "implementation" / "RELEASE_POSTURE_REBASELINE_v2.md").exists(),
            "paper2_bundle_contract_present": (REPO_ROOT / "docs" / "implementation" / "PAPER2_BUNDLE_CONTRACT_v1.md").exists(),
            "paper2_rocrate_profile_present": (REPO_ROOT / "docs" / "implementation" / "PAPER2_ROCRATE_PROFILE_v1.md").exists(),
            "pilot_site_policy_surfaces_present": all(
                (REPO_ROOT / relative).exists()
                for relative in (
                    "docs/clinical/SITE_DEVICE_QUALIFICATION_v1.md",
                    "docs/clinical/PILOT_SITE_STARTER_PACKET_v1.md",
                    "docs/clinical/PILOT_SITE_OPENING_CHECKLIST_v1.md",
                    "docs/clinical/CANONICAL_PILOT_FREEZE_POLICY_v1.md",
                )
            ),
            "multimodal_gate_surface_present": multimodal_gate["status"] == "authorized_research_only",
            "release_checks_present": all(
                (REPO_ROOT / relative).exists()
                for relative in (
                    "scripts/run_release_gate_check.sh",
                    "scripts/check_research_metadata.py",
                    "scripts/check_archive_readiness.py",
                )
            ),
        },
        "blocked_claims": [
            "doi_already_assigned",
            "canonical_public_repository_url_already_fixed",
            "clinical_readiness_or_validation",
            "clinical_decision_support",
            "validated_multimodal_raw_translator",
            "causal_or_therapeutic_sidecar_claims",
        ],
        "residual_blockers": [
            *archive_status["real_archive_blockers"],
            "B02_legacy_release_doc_language_still_needs_isolation",
            "B06_paper2_compatibility_residual",
            "COU_PILOT_DATA_INGESTION_still_partial",
        ],
        "publishable_now_as_companion_material": [
            "research_software_metadata_with_explicit_placeholders",
            "credibility_evidence_pack",
            "release_posture_and_context_of_use_contracts",
            "paper2_bundle_contract_and_rocrate_profile",
            "pilot_site_device_and_freeze_mock_policies",
            "multimodal_gate_and_evaluation_docs_as_research_only_surfaces",
        ],
        "do_not_publish_yet_as_final_public_release": [
            "canonical_software_archive_release",
            "doi_backed_software_record",
            "clinical_decision_support_positioning",
            "validated_multimodal_translator_positioning",
            "repository_url_or_archive_claims_not_frozen_in_repo",
        ],
        "release_checks": {
            "local_release_gate_runner_script_present": (REPO_ROOT / "scripts" / "run_release_gate_check.sh").exists(),
            "research_metadata_checker_present": (REPO_ROOT / "scripts" / "check_research_metadata.py").exists(),
            "archive_readiness_checker_present": (REPO_ROOT / "scripts" / "check_archive_readiness.py").exists(),
            "paper2_surface_conformance_contract_present": conformance["contract_version"] == "paper2-release-surface-conformance-v1",
        },
        "supporting_artifacts": [
            "LICENSE",
            "CITATION.cff",
            "codemeta.json",
            "docs/implementation/RESEARCH_SOFTWARE_METADATA_PACK_v1.md",
            "docs/implementation/ARCHIVE_AND_DOI_READINESS_v1.md",
            "docs/implementation/CREDIBILITY_EVIDENCE_PACK_v1.md",
            "docs/implementation/RELEASE_POSTURE_REBASELINE_v2.md",
            "docs/implementation/PAPER2_BUNDLE_CONTRACT_v1.md",
            "docs/implementation/PAPER2_ROCRATE_PROFILE_v1.md",
            "docs/clinical/SITE_DEVICE_QUALIFICATION_v1.md",
            "docs/clinical/PILOT_SITE_STARTER_PACKET_v1.md",
            "docs/clinical/PILOT_SITE_OPENING_CHECKLIST_v1.md",
            "docs/clinical/CANONICAL_PILOT_FREEZE_POLICY_v1.md",
            "docs/implementation/MULTIMODAL_TRANSLATOR_GATE_SUPERSESSION_v2.md",
            "docs/research/MULTIMODAL_TRANSLATOR_EVALUATION_PROTOCOL_v1.md",
            "data/contracts/release_posture_status_v1.json",
            "data/contracts/credibility_evidence_index_v1.json",
            "data/contracts/archive_readiness_status_v1.json",
            "data/contracts/paper2_release_surface_conformance_v1.json",
            "data/contracts/multimodal_translator_gate_status_v2.json",
            "scripts/run_release_gate_check.sh",
            "scripts/check_research_metadata.py",
            "scripts/check_archive_readiness.py",
        ],
        "supporting_tests": [
            "tests/test_research_software_metadata.py",
            "tests/test_archive_readiness.py",
            "tests/test_release_posture_status.py",
            "tests/test_release_gate_runner.py",
            "tests/test_paper2_release_surface_conformance.py",
            "tests/test_paper2_rocrate_export.py",
            "tests/test_multimodal_translator_gate_status.py",
            "tests/test_multimodal_translator_eval.py",
        ],
        "last_verified_by_prompt": "P117_P8_MIT_LICENSE_FREEZE",
        "next_recommended_action": (
            "P031_OPTIONAL_MANUAL_ARCHIVE_DRY_RUN"
            if status != "release_candidate_blocked"
            else "P118_P9_CANONICAL_PUBLIC_REPOSITORY_URL_FREEZE"
        ),
        "source_snapshot": {
            "credibility_contract_version": credibility["contract_version"],
            "multimodal_gate_status": multimodal_gate["status"],
            "clinical_decision_support_status": "blocked",
        },
    }


def build_public_release_candidate_packet(output_dir: str | Path) -> Path:
    target_dir = Path(output_dir)
    target_dir.mkdir(parents=True, exist_ok=True)

    computed_status = build_public_release_candidate_status()
    recorded_status = _read_json(RC_STATUS_PATH)
    if computed_status != recorded_status:
        raise AssertionError("public release candidate status drift")

    packet_payload = {
        "contract_version": "public-release-candidate-packet-v1",
        "built_at": _utc_now(),
        "status": recorded_status["status"],
        "status_contract_path": "data/contracts/public_release_candidate_status_v1.json",
        "release_scope": recorded_status["release_scope"],
        "included_sections": [
            {
                "section_id": "software_metadata",
                "category": "metadata",
                "paths": [
                    "CITATION.cff",
                    "codemeta.json",
                    "docs/implementation/RESEARCH_SOFTWARE_METADATA_PACK_v1.md",
                ],
            },
            {
                "section_id": "credibility_and_posture",
                "category": "governance",
                "paths": [
                    "docs/implementation/CREDIBILITY_EVIDENCE_PACK_v1.md",
                    "docs/implementation/RELEASE_POSTURE_REBASELINE_v2.md",
                    "data/contracts/release_posture_status_v1.json",
                    "data/contracts/credibility_evidence_index_v1.json",
                ],
            },
            {
                "section_id": "archive_boundary",
                "category": "archive_readiness",
                "paths": [
                    "docs/implementation/ARCHIVE_AND_DOI_READINESS_v1.md",
                    "data/contracts/archive_readiness_status_v1.json",
                ],
            },
            {
                "section_id": "paper2_packaging",
                "category": "research_artifact_packaging",
                "paths": [
                    "docs/implementation/PAPER2_BUNDLE_CONTRACT_v1.md",
                    "docs/implementation/PAPER2_ROCRATE_PROFILE_v1.md",
                    "data/contracts/paper2_release_surface_conformance_v1.json",
                ],
            },
            {
                "section_id": "pilot_site_policies",
                "category": "clinical_boundary_policy",
                "paths": [
                    "docs/clinical/SITE_DEVICE_QUALIFICATION_v1.md",
                    "docs/clinical/PILOT_SITE_STARTER_PACKET_v1.md",
                    "docs/clinical/PILOT_SITE_OPENING_CHECKLIST_v1.md",
                    "docs/clinical/CANONICAL_PILOT_FREEZE_POLICY_v1.md",
                ],
            },
            {
                "section_id": "multimodal_bounded_surface",
                "category": "research_only_optional_layer",
                "paths": [
                    "docs/implementation/MULTIMODAL_TRANSLATOR_GATE_SUPERSESSION_v2.md",
                    "docs/research/MULTIMODAL_RAW_TRANSLATORS_v1.md",
                    "docs/research/MULTIMODAL_TRANSLATOR_EVALUATION_PROTOCOL_v1.md",
                    "data/contracts/multimodal_translator_gate_status_v2.json",
                ],
            },
            {
                "section_id": "release_checks",
                "category": "verification",
                "paths": [
                    "scripts/run_release_gate_check.sh",
                    "scripts/check_research_metadata.py",
                    "scripts/check_archive_readiness.py",
                ],
            },
        ],
        "blocked_claims": recorded_status["blocked_claims"],
        "residual_blockers": recorded_status["residual_blockers"],
        "publishable_now_as_companion_material": recorded_status["publishable_now_as_companion_material"],
        "do_not_publish_yet_as_final_public_release": recorded_status["do_not_publish_yet_as_final_public_release"],
    }
    output_path = target_dir / PACKET_MANIFEST_FILENAME
    output_path.write_text(json.dumps(packet_payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return output_path


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build a public release candidate packet manifest from the current governed repo surfaces."
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=DEFAULT_OUTPUT_DIR,
        help="Directory where the public release candidate packet manifest will be written.",
    )
    args = parser.parse_args()

    output_path = build_public_release_candidate_packet(args.output_dir)
    print(
        json.dumps(
            {
                "status_contract_path": "data/contracts/public_release_candidate_status_v1.json",
                "status": _read_json(RC_STATUS_PATH)["status"],
                "packet_manifest_path": str(output_path),
            },
            ensure_ascii=False,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
