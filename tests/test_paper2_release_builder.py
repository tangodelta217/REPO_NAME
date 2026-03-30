from __future__ import annotations

import csv
import json
from pathlib import Path

from jsonschema import Draft7Validator
import pytest

import myopia_twin.paper2.release_builder as release_builder
from myopia_twin.paper2.release_builder import (
    PAPER2_ACCEPTANCE_SNAPSHOT_FILENAME,
    PAPER2_ACCEPTANCE_TABLE_FILENAME,
    PAPER2_RELEASE_CHECKSUMS_FILENAME,
    PAPER2_RELEASE_MANIFEST_FILENAME,
    PAPER2_THRESHOLD_NOTE_FILENAME,
    build_paper2_release,
)
from myopia_twin.report.paper2_threshold_note import build_paper2_threshold_note
from tests.test_paper2_acceptance_snapshot import _build_snapshot, _fixture_dirs


def _write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    fieldnames = list(rows[0].keys())
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def _materialize_governance_outputs(freeze_dir: Path, collection_root: Path) -> None:
    snapshot = _build_snapshot(freeze_dir, collection_root)
    (collection_root / PAPER2_ACCEPTANCE_SNAPSHOT_FILENAME).write_text(
        json.dumps(snapshot.to_json_dict(), indent=2, ensure_ascii=False, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    _write_csv(collection_root / PAPER2_ACCEPTANCE_TABLE_FILENAME, [item.to_row() for item in snapshot.rows])
    (collection_root / PAPER2_THRESHOLD_NOTE_FILENAME).write_text(
        build_paper2_threshold_note(snapshot),
        encoding="utf-8",
    )


def test_build_paper2_release_emits_valid_package(tmp_path) -> None:
    freeze_dir, collection_root = _fixture_dirs(tmp_path)
    _materialize_governance_outputs(freeze_dir, collection_root)
    release_dir = tmp_path / "release"

    result = build_paper2_release(
        collection_root=collection_root,
        output_release_dir=release_dir,
    )

    assert result.release_manifest_path.exists()
    assert result.checksum_manifest_path.exists()
    assert (release_dir / "paper2_acceptance_input_manifest.json").exists()
    assert (release_dir / "paper2_acceptance_lineage_manifest.json").exists()
    assert (release_dir / PAPER2_ACCEPTANCE_SNAPSHOT_FILENAME).exists()
    assert (release_dir / PAPER2_THRESHOLD_NOTE_FILENAME).exists()
    assert (release_dir / "analysis_bundle" / "bootstrap_settings_manifest.json").exists()
    assert (release_dir / "ranking_bundle" / "ranking_stability_table.csv").exists()
    assert (release_dir / "synthetic_recovery_bundle" / "parameter_recovery_error.csv").exists()


def test_release_manifest_validates_against_external_schema(tmp_path) -> None:
    freeze_dir, collection_root = _fixture_dirs(tmp_path)
    _materialize_governance_outputs(freeze_dir, collection_root)
    release_dir = tmp_path / "release"

    build_paper2_release(collection_root=collection_root, output_release_dir=release_dir)

    schema_path = (
        Path(__file__).resolve().parents[1]
        / "src"
        / "myopia_twin"
        / "paper2"
        / "schemas"
        / "releases"
        / "paper2_release.schema.json"
    )
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    payload = json.loads((release_dir / PAPER2_RELEASE_MANIFEST_FILENAME).read_text(encoding="utf-8"))
    errors = sorted(Draft7Validator(schema).iter_errors(payload), key=lambda item: (list(item.absolute_path), item.message))

    assert not errors


def test_release_checksums_list_expected_files_with_stable_order(tmp_path) -> None:
    freeze_dir, collection_root = _fixture_dirs(tmp_path)
    _materialize_governance_outputs(freeze_dir, collection_root)
    release_dir = tmp_path / "release"

    build_paper2_release(collection_root=collection_root, output_release_dir=release_dir)

    lines = (release_dir / PAPER2_RELEASE_CHECKSUMS_FILENAME).read_text(encoding="utf-8").splitlines()

    assert lines == sorted(lines, key=lambda item: item.split("  ", 1)[1])
    assert any(line.endswith("  paper2_acceptance_input_manifest.json") for line in lines)
    assert any(line.endswith("  paper2_acceptance_lineage_manifest.json") for line in lines)
    assert any(line.endswith(f"  {PAPER2_ACCEPTANCE_SNAPSHOT_FILENAME}") for line in lines)
    assert any(line.endswith(f"  {PAPER2_THRESHOLD_NOTE_FILENAME}") for line in lines)
    assert any(line.endswith("  schemas/collections/paper2_acceptance_input_collection.schema.json") for line in lines)
    assert all(not line.endswith(f"  {PAPER2_RELEASE_CHECKSUMS_FILENAME}") for line in lines)
    assert all(not line.endswith(f"  {PAPER2_RELEASE_MANIFEST_FILENAME}") for line in lines)


def test_dry_run_does_not_mutate_disk(tmp_path) -> None:
    freeze_dir, collection_root = _fixture_dirs(tmp_path)
    _materialize_governance_outputs(freeze_dir, collection_root)
    release_dir = tmp_path / "release"

    result = build_paper2_release(
        collection_root=collection_root,
        output_release_dir=release_dir,
        dry_run=True,
    )

    assert result.dry_run is True
    assert not release_dir.exists()


def test_existing_release_without_force_overwrite_aborts(tmp_path) -> None:
    freeze_dir, collection_root = _fixture_dirs(tmp_path)
    _materialize_governance_outputs(freeze_dir, collection_root)
    release_dir = tmp_path / "release"
    release_dir.mkdir()

    with pytest.raises(FileExistsError, match="existing_release_requires_force_overwrite"):
        build_paper2_release(collection_root=collection_root, output_release_dir=release_dir)


def test_missing_lineage_aborts_fail_closed(tmp_path) -> None:
    freeze_dir, collection_root = _fixture_dirs(tmp_path)
    _materialize_governance_outputs(freeze_dir, collection_root)
    (collection_root / "paper2_acceptance_lineage_manifest.json").unlink()

    with pytest.raises(ValueError, match="lineage_validation_failed"):
        build_paper2_release(collection_root=collection_root, output_release_dir=tmp_path / "release")


def test_missing_required_artifact_aborts_fail_closed(tmp_path) -> None:
    freeze_dir, collection_root = _fixture_dirs(tmp_path)
    _materialize_governance_outputs(freeze_dir, collection_root)
    (collection_root / "ranking_bundle" / "ranking_stability_table.csv").unlink()

    with pytest.raises(ValueError, match="bundle_validation_failed:paper2_ranking_bundle:required_artifact_missing"):
        build_paper2_release(collection_root=collection_root, output_release_dir=tmp_path / "release")


def test_schema_inventory_incomplete_aborts_fail_closed(tmp_path, monkeypatch) -> None:
    freeze_dir, collection_root = _fixture_dirs(tmp_path)
    _materialize_governance_outputs(freeze_dir, collection_root)

    original = release_builder._schema_inventory_sources

    def _broken_sources(validated):
        return [item for item in original(validated) if item.schema_role != "provenance_schema"]

    monkeypatch.setattr(release_builder, "_schema_inventory_sources", _broken_sources)

    with pytest.raises(ValueError, match="schema_inventory_incomplete:provenance_schema"):
        build_paper2_release(collection_root=collection_root, output_release_dir=tmp_path / "release")


def test_release_snapshot_preserves_prompt35_semantics(tmp_path) -> None:
    freeze_dir, collection_root = _fixture_dirs(tmp_path)
    _materialize_governance_outputs(freeze_dir, collection_root)
    release_dir = tmp_path / "release"

    build_paper2_release(collection_root=collection_root, output_release_dir=release_dir)

    original = json.loads((collection_root / PAPER2_ACCEPTANCE_SNAPSHOT_FILENAME).read_text(encoding="utf-8"))
    copied = json.loads((release_dir / PAPER2_ACCEPTANCE_SNAPSHOT_FILENAME).read_text(encoding="utf-8"))

    assert copied == original
    ranking_same = next(
        row
        for row in copied["rows"]
        if row["metric"] == "ranking_stability"
        and row["track"] == "primary_D"
        and row["regime"] == "D"
        and row["horizon_months"] == 12
        and row["device_stratum"] == "same_device"
    )
    ranking_harmonized = next(
        row
        for row in copied["rows"]
        if row["metric"] == "ranking_stability"
        and row["track"] == "primary_D"
        and row["regime"] == "D"
        and row["horizon_months"] == 12
        and row["device_stratum"] == "harmonized_device"
    )
    ranking_mixed = next(
        row
        for row in copied["rows"]
        if row["metric"] == "ranking_stability"
        and row["track"] == "primary_D"
        and row["regime"] == "D"
        and row["horizon_months"] == 12
        and row["device_stratum"] == "mixed_unharmonized"
    )
    assert ranking_same["status"] == "candidate_only_pending_governance"
    assert ranking_harmonized["device_stratum"] == "harmonized_device"
    assert ranking_mixed["evidence_state"] == "blocked"
    assert ranking_same["threshold_value"] is None


def test_release_threshold_note_preserves_prompt35_semantics(tmp_path) -> None:
    freeze_dir, collection_root = _fixture_dirs(tmp_path)
    _materialize_governance_outputs(freeze_dir, collection_root)
    release_dir = tmp_path / "release"

    build_paper2_release(collection_root=collection_root, output_release_dir=release_dir)

    note = (release_dir / PAPER2_THRESHOLD_NOTE_FILENAME).read_text(encoding="utf-8")
    assert "research_use_only_unapproved_pending_governance_not_validated_for_care" in note
    assert "candidate_only_pending_governance" in note
    assert "lineage_contract_id=paper2.acceptance_lineage.v1" in note
