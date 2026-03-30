from __future__ import annotations

import json
from pathlib import Path

import pytest

from myopia_twin.paper2.acceptance_input_assembler import assemble_paper2_acceptance_input
from myopia_twin.paper2.artifact_contracts import (
    PAPER2_ACCEPTANCE_INPUT_MANIFEST_FILENAME,
    PAPER2_ACCEPTANCE_LINEAGE_MANIFEST_FILENAME,
    validate_collection_root,
    validate_collection_lineage,
)
from tests.test_paper2_acceptance_snapshot import (
    _analysis_bundle_dir,
    _build_snapshot,
    _fixture_dirs,
    _ranking_bundle_dir,
    _synthetic_recovery_bundle_dir,
)


def _bundle_roots(analysis_dir: Path) -> dict[str, Path]:
    return {
        "analysis_bundle": _analysis_bundle_dir(analysis_dir),
        "ranking_bundle": _ranking_bundle_dir(analysis_dir),
        "synthetic_recovery_bundle": _synthetic_recovery_bundle_dir(analysis_dir),
    }


def _remove_assembled_manifests(analysis_dir: Path) -> None:
    for name in (
        PAPER2_ACCEPTANCE_INPUT_MANIFEST_FILENAME,
        PAPER2_ACCEPTANCE_LINEAGE_MANIFEST_FILENAME,
    ):
        path = analysis_dir / name
        if path.exists():
            path.unlink()


def test_acceptance_input_assembler_emits_valid_collection_manifest(tmp_path) -> None:
    _, analysis_dir = _fixture_dirs(tmp_path)
    manifest_path = analysis_dir / PAPER2_ACCEPTANCE_INPUT_MANIFEST_FILENAME
    lineage_path = analysis_dir / PAPER2_ACCEPTANCE_LINEAGE_MANIFEST_FILENAME
    _remove_assembled_manifests(analysis_dir)

    result = assemble_paper2_acceptance_input(
        analysis_bundle=_analysis_bundle_dir(analysis_dir),
        ranking_bundle=_ranking_bundle_dir(analysis_dir),
        synthetic_recovery_bundle=_synthetic_recovery_bundle_dir(analysis_dir),
        output_root=analysis_dir,
    )

    assert result.manifest_path.exists()
    assert lineage_path.exists()
    collection_result = validate_collection_root(analysis_dir, bundle_roots=_bundle_roots(analysis_dir))
    lineage_result = validate_collection_lineage(
        analysis_dir,
        collection_result=collection_result,
        bundle_roots=_bundle_roots(analysis_dir),
    )
    assert collection_result.validation_state == "valid"
    assert collection_result.validation_result == "collection_contract_valid"
    assert lineage_result.validation_state == "valid"
    assert lineage_result.validation_result == "lineage_contract_valid"


def test_emitted_manifest_derives_bundle_fields_from_validated_provenance(tmp_path) -> None:
    _, analysis_dir = _fixture_dirs(tmp_path)
    manifest_path = analysis_dir / PAPER2_ACCEPTANCE_INPUT_MANIFEST_FILENAME
    lineage_path = analysis_dir / PAPER2_ACCEPTANCE_LINEAGE_MANIFEST_FILENAME
    _remove_assembled_manifests(analysis_dir)

    assemble_paper2_acceptance_input(
        analysis_bundle=_analysis_bundle_dir(analysis_dir),
        ranking_bundle=_ranking_bundle_dir(analysis_dir),
        synthetic_recovery_bundle=_synthetic_recovery_bundle_dir(analysis_dir),
        output_root=analysis_dir,
    )

    payload = json.loads(manifest_path.read_text(encoding="utf-8"))
    ranking_entry = next(item for item in payload["bundles"] if item["bundle_slot"] == "ranking_bundle")
    ranking_provenance = json.loads(
        (_ranking_bundle_dir(analysis_dir) / "artifact_bundle_provenance.json").read_text(encoding="utf-8")
    )
    assert ranking_entry["bundle_contract_id"] == ranking_provenance["bundle_contract_id"]
    assert ranking_entry["bundle_contract_version"] == ranking_provenance["bundle_contract_version"]
    assert ranking_entry["producer_id"] == ranking_provenance["producer_id"]
    assert ranking_entry["run_id"] == ranking_provenance["run_id"]
    assert ranking_entry["parameter_fingerprint_sha256"] == ranking_provenance["parameter_fingerprint_sha256"]
    lineage_payload = json.loads(lineage_path.read_text(encoding="utf-8"))
    lineage_entry = next(item for item in lineage_payload["bundles"] if item["bundle_slot"] == "ranking_bundle")
    assert lineage_entry["producer_id"] == ranking_provenance["producer_id"]
    assert lineage_entry["run_id"] == ranking_provenance["run_id"]
    assert lineage_entry["bundle_contract_id"] == ranking_provenance["bundle_contract_id"]
    assert lineage_entry["parameter_fingerprint_sha256"] == ranking_provenance["parameter_fingerprint_sha256"]


def test_missing_analysis_bundle_fails_without_partial_manifest(tmp_path) -> None:
    _, analysis_dir = _fixture_dirs(tmp_path)
    manifest_path = analysis_dir / PAPER2_ACCEPTANCE_INPUT_MANIFEST_FILENAME
    lineage_path = analysis_dir / PAPER2_ACCEPTANCE_LINEAGE_MANIFEST_FILENAME
    _remove_assembled_manifests(analysis_dir)

    with pytest.raises(FileNotFoundError):
        assemble_paper2_acceptance_input(
            analysis_bundle=analysis_dir / "missing_analysis_bundle",
            ranking_bundle=_ranking_bundle_dir(analysis_dir),
            synthetic_recovery_bundle=_synthetic_recovery_bundle_dir(analysis_dir),
            output_root=analysis_dir,
        )

    assert not manifest_path.exists()
    assert not lineage_path.exists()


def test_missing_ranking_bundle_fails_without_partial_manifest(tmp_path) -> None:
    _, analysis_dir = _fixture_dirs(tmp_path)
    manifest_path = analysis_dir / PAPER2_ACCEPTANCE_INPUT_MANIFEST_FILENAME
    lineage_path = analysis_dir / PAPER2_ACCEPTANCE_LINEAGE_MANIFEST_FILENAME
    _remove_assembled_manifests(analysis_dir)

    with pytest.raises(FileNotFoundError):
        assemble_paper2_acceptance_input(
            analysis_bundle=_analysis_bundle_dir(analysis_dir),
            ranking_bundle=analysis_dir / "missing_ranking_bundle",
            synthetic_recovery_bundle=_synthetic_recovery_bundle_dir(analysis_dir),
            output_root=analysis_dir,
        )

    assert not manifest_path.exists()
    assert not lineage_path.exists()


def test_missing_synthetic_recovery_bundle_fails_without_partial_manifest(tmp_path) -> None:
    _, analysis_dir = _fixture_dirs(tmp_path)
    manifest_path = analysis_dir / PAPER2_ACCEPTANCE_INPUT_MANIFEST_FILENAME
    lineage_path = analysis_dir / PAPER2_ACCEPTANCE_LINEAGE_MANIFEST_FILENAME
    _remove_assembled_manifests(analysis_dir)

    with pytest.raises(FileNotFoundError):
        assemble_paper2_acceptance_input(
            analysis_bundle=_analysis_bundle_dir(analysis_dir),
            ranking_bundle=_ranking_bundle_dir(analysis_dir),
            synthetic_recovery_bundle=analysis_dir / "missing_synthetic_recovery_bundle",
            output_root=analysis_dir,
        )

    assert not manifest_path.exists()
    assert not lineage_path.exists()


def test_invalid_bundle_aborts_fail_closed(tmp_path) -> None:
    _, analysis_dir = _fixture_dirs(tmp_path)
    manifest_path = analysis_dir / PAPER2_ACCEPTANCE_INPUT_MANIFEST_FILENAME
    lineage_path = analysis_dir / PAPER2_ACCEPTANCE_LINEAGE_MANIFEST_FILENAME
    _remove_assembled_manifests(analysis_dir)
    (_ranking_bundle_dir(analysis_dir) / "artifact_bundle_provenance.json").unlink()

    with pytest.raises(ValueError, match="bundle_validation_failed:ranking_bundle"):
        assemble_paper2_acceptance_input(
            analysis_bundle=_analysis_bundle_dir(analysis_dir),
            ranking_bundle=_ranking_bundle_dir(analysis_dir),
            synthetic_recovery_bundle=_synthetic_recovery_bundle_dir(analysis_dir),
            output_root=analysis_dir,
        )

    assert not manifest_path.exists()
    assert not lineage_path.exists()


def test_dry_run_does_not_mutate_disk(tmp_path) -> None:
    _, analysis_dir = _fixture_dirs(tmp_path)
    manifest_path = analysis_dir / PAPER2_ACCEPTANCE_INPUT_MANIFEST_FILENAME
    lineage_path = analysis_dir / PAPER2_ACCEPTANCE_LINEAGE_MANIFEST_FILENAME
    _remove_assembled_manifests(analysis_dir)

    result = assemble_paper2_acceptance_input(
        analysis_bundle=_analysis_bundle_dir(analysis_dir),
        ranking_bundle=_ranking_bundle_dir(analysis_dir),
        synthetic_recovery_bundle=_synthetic_recovery_bundle_dir(analysis_dir),
        output_root=analysis_dir,
        dry_run=True,
    )

    assert result.dry_run is True
    assert not manifest_path.exists()
    assert not lineage_path.exists()


def test_existing_manifest_requires_force_overwrite(tmp_path) -> None:
    _, analysis_dir = _fixture_dirs(tmp_path)

    with pytest.raises(FileExistsError, match="existing_manifest_requires_force_overwrite"):
        assemble_paper2_acceptance_input(
            analysis_bundle=_analysis_bundle_dir(analysis_dir),
            ranking_bundle=_ranking_bundle_dir(analysis_dir),
            synthetic_recovery_bundle=_synthetic_recovery_bundle_dir(analysis_dir),
            output_root=analysis_dir,
        )


def test_inconsistent_available_source_revision_fails_explicitly(tmp_path) -> None:
    _, analysis_dir = _fixture_dirs(tmp_path)
    manifest_path = analysis_dir / PAPER2_ACCEPTANCE_INPUT_MANIFEST_FILENAME
    lineage_path = analysis_dir / PAPER2_ACCEPTANCE_LINEAGE_MANIFEST_FILENAME
    _remove_assembled_manifests(analysis_dir)
    analysis_provenance_path = _analysis_bundle_dir(analysis_dir) / "artifact_bundle_provenance.json"
    ranking_provenance_path = _ranking_bundle_dir(analysis_dir) / "artifact_bundle_provenance.json"
    analysis_provenance = json.loads(analysis_provenance_path.read_text(encoding="utf-8"))
    ranking_provenance = json.loads(ranking_provenance_path.read_text(encoding="utf-8"))
    analysis_provenance["source_context"]["source_revision_state"] = "available"
    analysis_provenance["source_context"]["source_revision"] = "rev-analysis"
    ranking_provenance["source_context"]["source_revision_state"] = "available"
    ranking_provenance["source_context"]["source_revision"] = "rev-ranking"
    analysis_provenance_path.write_text(json.dumps(analysis_provenance, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    ranking_provenance_path.write_text(json.dumps(ranking_provenance, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    with pytest.raises(ValueError, match="inconsistent_source_revision_available"):
        assemble_paper2_acceptance_input(
            analysis_bundle=_analysis_bundle_dir(analysis_dir),
            ranking_bundle=_ranking_bundle_dir(analysis_dir),
            synthetic_recovery_bundle=_synthetic_recovery_bundle_dir(analysis_dir),
            output_root=analysis_dir,
        )

    assert not manifest_path.exists()
    assert not lineage_path.exists()


def test_acceptance_snapshot_behavior_is_preserved_with_assembled_collection(tmp_path) -> None:
    freeze_dir, analysis_dir = _fixture_dirs(tmp_path)
    _remove_assembled_manifests(analysis_dir)

    assemble_paper2_acceptance_input(
        analysis_bundle=_analysis_bundle_dir(analysis_dir),
        ranking_bundle=_ranking_bundle_dir(analysis_dir),
        synthetic_recovery_bundle=_synthetic_recovery_bundle_dir(analysis_dir),
        output_root=analysis_dir,
    )
    snapshot = _build_snapshot(freeze_dir, analysis_dir)

    row = next(
        item
        for item in snapshot.rows
        if item.metric == "ranking_stability"
        and item.track == "primary_D"
        and item.regime == "D"
        and item.horizon_months == 12
        and item.device_stratum == "same_device"
    )
    assert row.status == "candidate_only_pending_governance"
    assert row.evidence_state == "evaluable"


def test_lineage_manifest_contains_collection_binding_and_run_family(tmp_path) -> None:
    _, analysis_dir = _fixture_dirs(tmp_path)
    manifest_path = analysis_dir / PAPER2_ACCEPTANCE_INPUT_MANIFEST_FILENAME
    lineage_path = analysis_dir / PAPER2_ACCEPTANCE_LINEAGE_MANIFEST_FILENAME
    _remove_assembled_manifests(analysis_dir)

    result = assemble_paper2_acceptance_input(
        analysis_bundle=_analysis_bundle_dir(analysis_dir),
        ranking_bundle=_ranking_bundle_dir(analysis_dir),
        synthetic_recovery_bundle=_synthetic_recovery_bundle_dir(analysis_dir),
        output_root=analysis_dir,
    )

    manifest_payload = json.loads(manifest_path.read_text(encoding="utf-8"))
    lineage_payload = json.loads(lineage_path.read_text(encoding="utf-8"))

    assert result.lineage_manifest_path == lineage_path
    assert lineage_payload["collection_contract_id"] == manifest_payload["collection_contract_id"]
    assert lineage_payload["collection_contract_version"] == manifest_payload["collection_contract_version"]
    assert lineage_payload["run_family_id"]
    assert len(lineage_payload["run_family_id"]) == 64
    assert [item["bundle_slot"] for item in lineage_payload["bundles"]] == [
        "analysis_bundle",
        "ranking_bundle",
        "synthetic_recovery_bundle",
    ]
