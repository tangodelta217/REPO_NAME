from __future__ import annotations

import json
from pathlib import Path

from myopia_twin.paper2.release_builder import PAPER2_RELEASE_MANIFEST_FILENAME, build_paper2_release
from myopia_twin.paper2.release_bundle import PAPER2_RELEASE_BUNDLE_MANIFEST_FILENAME, build_paper2_release_bundle
from myopia_twin.paper2.rocrate_export import (
    evaluate_paper2_release_surface_conformance,
    load_paper2_release_surface_conformance_contract,
)
from tests.test_paper2_acceptance_snapshot import _fixture_dirs
from tests.test_paper2_release_builder import _materialize_governance_outputs


def _build_surface_pair(tmp_path: Path) -> tuple[Path, Path]:
    bundle_result = build_paper2_release_bundle(
        output_dir=tmp_path / "paper2-release-bundle",
        max_patients_per_regime=1,
    )
    fixture_root = tmp_path / "governance-fixture"
    fixture_root.mkdir()
    freeze_dir, collection_root = _fixture_dirs(fixture_root)
    _materialize_governance_outputs(freeze_dir, collection_root)
    release_dir = tmp_path / "paper2-governance-release"
    build_paper2_release(collection_root=collection_root, output_release_dir=release_dir)
    return bundle_result.output_dir, release_dir


def test_conformance_contract_declares_required_checks() -> None:
    contract = load_paper2_release_surface_conformance_contract()

    assert contract["contract_version"] == "paper2-release-surface-conformance-v1"
    assert contract["required_shared_fields"] == [
        "model_version",
        "priors_version",
        "release_gate_version",
    ]
    assert {item["check_id"] for item in contract["checks"]} >= {
        "shared_model_version",
        "shared_priors_version",
        "shared_release_gate_version",
        "bundle_provenance_minimum",
        "governance_provenance_minimum",
        "checksums_present_both",
        "support_surface_coherent",
        "abstention_surface_coherent",
        "research_only_boundary_present",
    }


def test_release_surface_conformance_passes_for_current_repo_outputs(tmp_path: Path) -> None:
    bundle_root, governance_root = _build_surface_pair(tmp_path)

    result = evaluate_paper2_release_surface_conformance(
        release_bundle_root=bundle_root,
        governance_release_root=governance_root,
    )

    assert result.overall_status == "conformant"
    assert all(check["status"] == "pass" for check in result.checks)
    assert result.release_bundle_summary["model_version"] == result.governance_release_summary["model_version"]
    assert result.release_bundle_summary["priors_version"] == result.governance_release_summary["priors_version"]
    assert result.release_bundle_summary["release_gate_version"] == result.governance_release_summary[
        "release_gate_version"
    ]


def test_release_surface_conformance_detects_shared_version_drift(tmp_path: Path) -> None:
    bundle_root, governance_root = _build_surface_pair(tmp_path)
    manifest_path = governance_root / PAPER2_RELEASE_MANIFEST_FILENAME
    payload = json.loads(manifest_path.read_text(encoding="utf-8"))
    payload["surface_conformance_summary"]["model_version"] = "wrong-model-version"
    manifest_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")

    result = evaluate_paper2_release_surface_conformance(
        release_bundle_root=bundle_root,
        governance_release_root=governance_root,
    )

    assert result.overall_status == "drift_detected"
    assert any(check["check_id"] == "shared_model_version" and check["status"] == "fail" for check in result.checks)


def test_both_release_surfaces_expose_surface_conformance_summary(tmp_path: Path) -> None:
    bundle_root, governance_root = _build_surface_pair(tmp_path)
    bundle_manifest = json.loads((bundle_root / PAPER2_RELEASE_BUNDLE_MANIFEST_FILENAME).read_text(encoding="utf-8"))
    governance_manifest = json.loads((governance_root / PAPER2_RELEASE_MANIFEST_FILENAME).read_text(encoding="utf-8"))

    assert bundle_manifest["surface_conformance_summary"]["surface_id"] == "paper2_release_bundle"
    assert governance_manifest["surface_conformance_summary"]["surface_id"] == "paper2_governance_release"
    assert bundle_manifest["surface_conformance_summary"]["summary_contract_version"] == (
        "paper2-release-surface-conformance-summary-v1"
    )
    assert governance_manifest["surface_conformance_summary"]["summary_contract_version"] == (
        "paper2-release-surface-conformance-summary-v1"
    )
