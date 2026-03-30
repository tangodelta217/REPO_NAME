from __future__ import annotations

import csv
from hashlib import sha256
import json
from pathlib import Path

import myopia_twin.paper2.artifact_contracts as artifact_contracts
from myopia_twin.paper2.artifact_contracts import (
    PAPER2_ACCEPTANCE_INPUT_MANIFEST_FILENAME,
    PAPER2_ACCEPTANCE_LINEAGE_MANIFEST_FILENAME,
    clear_schema_contract_caches,
    validate_acceptance_snapshot_artifacts,
    validate_csv_artifact,
    validate_collection_root,
    validate_collection_lineage,
    validate_json_artifact,
)
from tests.test_paper2_acceptance_snapshot import (
    _analysis_bundle_dir,
    _fixture_dirs,
    _ranking_bundle_dir,
    _synthetic_recovery_bundle_dir,
    _write_analysis_bundle_provenance,
    _write_ranking_bundle_provenance,
    _write_synthetic_recovery_bundle_provenance,
)


def _write_csv(path: Path, fieldnames: list[str], rows: list[dict[str, object]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def _canonical_json_bytes(payload: dict[str, object]) -> bytes:
    return json.dumps(payload, ensure_ascii=False, separators=(",", ":"), sort_keys=True).encode("utf-8")


def _sha256_bytes(data: bytes) -> str:
    return sha256(data).hexdigest()


def _sync_lineage_collection_hashes(
    *,
    collection_path: Path,
    lineage_path: Path,
    collection_payload: dict[str, object],
    lineage_payload: dict[str, object],
) -> None:
    collection_bytes = json.dumps(collection_payload, indent=2, ensure_ascii=False, sort_keys=True).encode("utf-8") + b"\n"
    collection_sha = _sha256_bytes(collection_bytes)
    lineage_payload["collection_manifest_sha256"] = collection_sha
    lineage_payload["run_family_id"] = _sha256_bytes(
        _canonical_json_bytes(
            {
                "collection_manifest_sha256": collection_sha,
                "bundles": lineage_payload["bundles"],
            }
        )
    )
    collection_path.write_bytes(collection_bytes)
    lineage_path.write_text(json.dumps(lineage_payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def _validate_collection(analysis_dir: Path):
    return validate_acceptance_snapshot_artifacts(
        bootstrap_settings_manifest_path=_analysis_bundle_dir(analysis_dir) / "bootstrap_settings_manifest.json",
        profile_likelihood_settings_manifest_path=_analysis_bundle_dir(analysis_dir)
        / "profile_likelihood_settings_manifest.json",
        al_forecast_metrics_path=_analysis_bundle_dir(analysis_dir) / "al_forecast_metrics.csv",
        se_forecast_metrics_path=_analysis_bundle_dir(analysis_dir) / "se_forecast_metrics.csv",
        low_confidence_summary_path=_analysis_bundle_dir(analysis_dir) / "low_confidence_summary.csv",
        identifiability_summary_path=_analysis_bundle_dir(analysis_dir) / "identifiability_summary.csv",
        ranking_stability_table_path=_ranking_bundle_dir(analysis_dir) / "ranking_stability_table.csv",
        ranking_block_reasons_path=_ranking_bundle_dir(analysis_dir) / "ranking_block_reasons.csv",
        treatment_provenance_manifest_path=_ranking_bundle_dir(analysis_dir) / "treatment_provenance_manifest.json",
        parameter_recovery_error_path=_synthetic_recovery_bundle_dir(analysis_dir) / "parameter_recovery_error.csv",
        synthetic_recovery_results_path=_synthetic_recovery_bundle_dir(analysis_dir)
        / "synthetic_recovery_results.csv",
        recovery_block_reasons_path=_synthetic_recovery_bundle_dir(analysis_dir) / "recovery_block_reasons.csv",
        replay_design_manifest_path=_synthetic_recovery_bundle_dir(analysis_dir) / "replay_design_manifest.json",
        synthetic_truth_manifest_path=_synthetic_recovery_bundle_dir(analysis_dir) / "synthetic_truth_manifest.json",
    )


def _bundle_roots(analysis_dir: Path) -> dict[str, Path]:
    return {
        "analysis_bundle": _analysis_bundle_dir(analysis_dir),
        "ranking_bundle": _ranking_bundle_dir(analysis_dir),
        "synthetic_recovery_bundle": _synthetic_recovery_bundle_dir(analysis_dir),
    }


def test_valid_manifest_contract_is_accepted(tmp_path) -> None:
    freeze_dir, analysis_dir = _fixture_dirs(tmp_path)
    path = _ranking_bundle_dir(analysis_dir) / "treatment_provenance_manifest.json"

    result = validate_json_artifact(path, "treatment_provenance_manifest")

    assert result.validation_state == "valid"
    assert result.read_contract_version == "paper2-treatment-provenance-v1"
    assert result.schema_id == "paper2.treatment_provenance_manifest.schema"
    assert result.schema_version == "1.0.0"
    assert result.bundle_contract_id == "paper2.ranking_bundle_contract.v1"


def test_manifest_with_wrong_contract_version_is_insufficient_evidence(tmp_path) -> None:
    freeze_dir, analysis_dir = _fixture_dirs(tmp_path)
    path = _synthetic_recovery_bundle_dir(analysis_dir) / "synthetic_truth_manifest.json"
    path.write_text(
        json.dumps(
            {
                "contract_version": "wrong-version",
                "cohort_freeze_identifier": "freeze-001",
                "replay_design_identifier": "freeze-001:replay-design-v1",
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    _write_synthetic_recovery_bundle_provenance(freeze_dir, _synthetic_recovery_bundle_dir(analysis_dir))

    result = validate_json_artifact(path, "synthetic_truth_manifest")

    assert result.validation_state == "insufficient_evidence"
    assert result.validation_result == "contract_version_invalid"


def test_manifest_with_missing_external_schema_is_insufficient_evidence(tmp_path, monkeypatch) -> None:
    _, analysis_dir = _fixture_dirs(tmp_path)
    path = _ranking_bundle_dir(analysis_dir) / "treatment_provenance_manifest.json"
    clear_schema_contract_caches()
    monkeypatch.setitem(
        artifact_contracts._JSON_SCHEMA_FILES,
        "treatment_provenance_manifest",
        "manifests/does_not_exist.schema.json",
    )
    clear_schema_contract_caches()
    try:
        result = validate_json_artifact(path, "treatment_provenance_manifest")
    finally:
        clear_schema_contract_caches()

    assert result.validation_state == "insufficient_evidence"
    assert result.validation_result == "schema_missing"


def test_valid_csv_contract_is_accepted_and_extra_columns_are_tolerated(tmp_path) -> None:
    freeze_dir, analysis_dir = _fixture_dirs(tmp_path)
    path = _ranking_bundle_dir(analysis_dir) / "ranking_stability_table.csv"
    rows = []
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        fieldnames = list(reader.fieldnames or [])
        rows = list(reader)
    extra_fieldnames = fieldnames + ["extra_column"]
    for row in rows:
        row["extra_column"] = "kept"
    _write_csv(path, extra_fieldnames, rows)
    _write_ranking_bundle_provenance(freeze_dir, _ranking_bundle_dir(analysis_dir))

    result = validate_csv_artifact(path, "ranking_stability_table")

    assert result.validation_state == "valid"
    assert len(result.rows) >= 1
    assert result.schema_id == "paper2.ranking_stability_table.schema"


def test_csv_missing_required_column_is_insufficient_evidence(tmp_path) -> None:
    freeze_dir, analysis_dir = _fixture_dirs(tmp_path)
    path = _synthetic_recovery_bundle_dir(analysis_dir) / "parameter_recovery_error.csv"
    _write_csv(
        path,
        [
            "metric",
            "analysis_track",
            "regime",
            "horizon_months",
            "device_stratum",
            "sample_count",
            "evaluable_count",
            "empty_stratum",
        ],
        [
            {
                "metric": "parameter_recovery_error",
                "analysis_track": "primary_D",
                "regime": "D",
                "horizon_months": 12,
                "device_stratum": "same_device",
                "sample_count": 2,
                "evaluable_count": 2,
                "empty_stratum": False,
            }
        ],
    )
    _write_synthetic_recovery_bundle_provenance(freeze_dir, _synthetic_recovery_bundle_dir(analysis_dir))

    result = validate_csv_artifact(path, "parameter_recovery_error")

    assert result.validation_state == "insufficient_evidence"
    assert result.validation_result == "missing_required_columns"


def test_missing_csv_artifact_is_missing_artifact(tmp_path) -> None:
    result = validate_csv_artifact(tmp_path / "missing.csv", "recovery_block_reasons")

    assert result.validation_state == "missing_artifact"


def test_header_only_csv_is_not_run(tmp_path) -> None:
    freeze_dir, analysis_dir = _fixture_dirs(tmp_path)
    path = _ranking_bundle_dir(analysis_dir) / "ranking_block_reasons.csv"
    _write_csv(
        path,
        [
            "replay_window_id",
            "analysis_track",
            "regime",
            "horizon_months",
            "device_stratum",
            "ranking_case_status",
        ],
        [],
    )
    _write_ranking_bundle_provenance(freeze_dir, _ranking_bundle_dir(analysis_dir))

    result = validate_csv_artifact(path, "ranking_block_reasons")

    assert result.validation_state == "not_run"


def test_csv_duplicate_granularity_is_insufficient_evidence(tmp_path) -> None:
    freeze_dir, analysis_dir = _fixture_dirs(tmp_path)
    path = _ranking_bundle_dir(analysis_dir) / "ranking_stability_table.csv"
    _write_csv(
        path,
        [
            "metric",
            "analysis_track",
            "regime",
            "horizon_months",
            "device_stratum",
            "replay_window_count",
            "evaluable_window_count",
            "blocked_window_count",
            "ranking_stability_mean",
            "ranking_stability_min",
            "ranking_stability_max",
            "unsupported_counterfactual_count",
            "prior_dominated_signal_count",
            "adherence_ambiguous_count",
            "insufficient_switching_information_count",
            "confounding_sensitive_count",
            "no_evaluable_counterfactual_window_count",
            "empty_stratum",
        ],
        [
            {
                "metric": "ranking_stability",
                "analysis_track": "primary_D",
                "regime": "D",
                "horizon_months": 12,
                "device_stratum": "same_device",
                "replay_window_count": 2,
                "evaluable_window_count": 2,
                "blocked_window_count": 0,
                "ranking_stability_mean": 0.75,
                "ranking_stability_min": 0.5,
                "ranking_stability_max": 1.0,
                "unsupported_counterfactual_count": 0,
                "prior_dominated_signal_count": 0,
                "adherence_ambiguous_count": 0,
                "insufficient_switching_information_count": 0,
                "confounding_sensitive_count": 2,
                "no_evaluable_counterfactual_window_count": 0,
                "empty_stratum": False,
            },
            {
                "metric": "ranking_stability",
                "analysis_track": "primary_D",
                "regime": "D",
                "horizon_months": 12,
                "device_stratum": "same_device",
                "replay_window_count": 1,
                "evaluable_window_count": 1,
                "blocked_window_count": 0,
                "ranking_stability_mean": 1.0,
                "ranking_stability_min": 1.0,
                "ranking_stability_max": 1.0,
                "unsupported_counterfactual_count": 0,
                "prior_dominated_signal_count": 0,
                "adherence_ambiguous_count": 0,
                "insufficient_switching_information_count": 0,
                "confounding_sensitive_count": 1,
                "no_evaluable_counterfactual_window_count": 0,
                "empty_stratum": False,
            },
        ],
    )
    _write_ranking_bundle_provenance(freeze_dir, _ranking_bundle_dir(analysis_dir))

    result = validate_csv_artifact(path, "ranking_stability_table")

    assert result.validation_state == "insufficient_evidence"
    assert result.validation_result == "duplicate_granularity"


def test_bundle_registry_missing_is_insufficient_evidence(tmp_path, monkeypatch) -> None:
    _, analysis_dir = _fixture_dirs(tmp_path)
    path = _ranking_bundle_dir(analysis_dir) / "ranking_stability_table.csv"
    clear_schema_contract_caches()
    monkeypatch.setattr(
        artifact_contracts,
        "_BUNDLE_REGISTRY_FILE",
        "bundles/does_not_exist.json",
    )
    clear_schema_contract_caches()
    try:
        result = validate_csv_artifact(path, "ranking_stability_table")
    finally:
        clear_schema_contract_caches()

    assert result.validation_state == "insufficient_evidence"
    assert result.validation_result == "bundle_validation_failed"


def test_bundle_contract_version_mismatch_is_insufficient_evidence(tmp_path) -> None:
    _, analysis_dir = _fixture_dirs(tmp_path)
    provenance_path = _ranking_bundle_dir(analysis_dir) / "artifact_bundle_provenance.json"
    payload = json.loads(provenance_path.read_text(encoding="utf-8"))
    payload["bundle_contract_version"] = "wrong-version"
    provenance_path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    result = validate_csv_artifact(_ranking_bundle_dir(analysis_dir) / "ranking_stability_table.csv", "ranking_stability_table")

    assert result.validation_state == "insufficient_evidence"
    assert result.validation_result == "bundle_validation_failed"


def test_producer_id_not_allowed_is_insufficient_evidence(tmp_path) -> None:
    _, analysis_dir = _fixture_dirs(tmp_path)
    provenance_path = _synthetic_recovery_bundle_dir(analysis_dir) / "artifact_bundle_provenance.json"
    payload = json.loads(provenance_path.read_text(encoding="utf-8"))
    payload["producer_id"] = "tests.invalid_producer"
    provenance_path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    result = validate_csv_artifact(
        _synthetic_recovery_bundle_dir(analysis_dir) / "parameter_recovery_error.csv",
        "parameter_recovery_error",
    )

    assert result.validation_state == "insufficient_evidence"
    assert result.validation_result == "bundle_validation_failed"


def test_required_bundle_artifact_missing_invalidates_present_artifact(tmp_path) -> None:
    _, analysis_dir = _fixture_dirs(tmp_path)
    (_ranking_bundle_dir(analysis_dir) / "ranking_block_reasons.csv").unlink()

    result = validate_json_artifact(
        _ranking_bundle_dir(analysis_dir) / "treatment_provenance_manifest.json",
        "treatment_provenance_manifest",
    )

    assert result.validation_state == "insufficient_evidence"
    assert result.validation_result == "bundle_validation_failed"
    assert result.bundle_contract_id == "paper2.ranking_bundle_contract.v1"


def test_consumed_artifact_not_listed_in_bundle_contract_is_insufficient_evidence(tmp_path) -> None:
    freeze_dir, analysis_dir = _fixture_dirs(tmp_path)
    analysis_bundle_dir = _analysis_bundle_dir(analysis_dir)
    ranking_path = analysis_bundle_dir / "ranking_stability_table.csv"
    ranking_path.write_text(
        (_ranking_bundle_dir(analysis_dir) / "ranking_stability_table.csv").read_text(encoding="utf-8"),
        encoding="utf-8",
    )
    _write_analysis_bundle_provenance(freeze_dir, analysis_bundle_dir)

    result = validate_csv_artifact(ranking_path, "ranking_stability_table")

    assert result.validation_state == "insufficient_evidence"
    assert result.validation_result == "bundle_validation_failed"


def test_extra_unconsumed_output_is_tolerated_when_bundle_contract_allows_it(tmp_path) -> None:
    _, analysis_dir = _fixture_dirs(tmp_path)
    extra_path = _analysis_bundle_dir(analysis_dir) / "notes.txt"
    extra_path.write_text("ignored\n", encoding="utf-8")

    result = validate_csv_artifact(_analysis_bundle_dir(analysis_dir) / "al_forecast_metrics.csv", "al_forecast_metrics")

    assert result.validation_state == "valid"


def test_collection_manifest_validates_aggregated_layout(tmp_path) -> None:
    _, analysis_dir = _fixture_dirs(tmp_path)

    artifacts = _validate_collection(analysis_dir)

    assert artifacts.collection.validation_state == "valid"
    assert artifacts.collection.validation_result == "collection_contract_valid"
    assert artifacts.lineage.validation_state == "valid"
    assert artifacts.lineage.validation_result == "lineage_contract_valid"
    assert artifacts.ranking_stability_table.validation_state == "valid"
    assert artifacts.ranking_stability_table.collection_contract_id == "paper2.acceptance_input_collection.v1"
    assert artifacts.ranking_stability_table.bundle_slot == "ranking_bundle"


def test_collection_schema_missing_is_insufficient_evidence(tmp_path, monkeypatch) -> None:
    _, analysis_dir = _fixture_dirs(tmp_path)
    clear_schema_contract_caches()
    monkeypatch.setattr(
        artifact_contracts,
        "_COLLECTION_SCHEMA_FILE",
        "collections/does_not_exist.schema.json",
    )
    clear_schema_contract_caches()
    try:
        artifacts = _validate_collection(analysis_dir)
    finally:
        clear_schema_contract_caches()

    assert artifacts.collection.validation_state == "insufficient_evidence"
    assert artifacts.ranking_stability_table.validation_state == "insufficient_evidence"
    assert artifacts.ranking_stability_table.validation_result == "collection_validation_failed"


def test_aggregated_layout_without_root_manifest_is_insufficient_evidence(tmp_path) -> None:
    _, analysis_dir = _fixture_dirs(tmp_path)
    (analysis_dir / PAPER2_ACCEPTANCE_INPUT_MANIFEST_FILENAME).unlink()

    artifacts = _validate_collection(analysis_dir)

    assert artifacts.collection.validation_state == "insufficient_evidence"
    assert artifacts.collection.validation_result == "collection_manifest_missing"
    assert artifacts.al_forecast_metrics.validation_state == "insufficient_evidence"
    assert artifacts.al_forecast_metrics.validation_result == "collection_validation_failed"


def test_lineage_manifest_missing_is_insufficient_evidence(tmp_path) -> None:
    _, analysis_dir = _fixture_dirs(tmp_path)
    (analysis_dir / PAPER2_ACCEPTANCE_LINEAGE_MANIFEST_FILENAME).unlink()

    artifacts = _validate_collection(analysis_dir)

    assert artifacts.collection.validation_state == "valid"
    assert artifacts.lineage.validation_state == "insufficient_evidence"
    assert artifacts.lineage.validation_result == "lineage_manifest_missing"
    assert artifacts.ranking_stability_table.validation_state == "insufficient_evidence"
    assert artifacts.ranking_stability_table.validation_result == "lineage_validation_failed"


def test_lineage_schema_missing_is_insufficient_evidence(tmp_path, monkeypatch) -> None:
    _, analysis_dir = _fixture_dirs(tmp_path)
    clear_schema_contract_caches()
    monkeypatch.setattr(
        artifact_contracts,
        "_LINEAGE_SCHEMA_FILE",
        "collections/does_not_exist_lineage.schema.json",
    )
    clear_schema_contract_caches()
    try:
        artifacts = _validate_collection(analysis_dir)
    finally:
        clear_schema_contract_caches()

    assert artifacts.lineage.validation_state == "insufficient_evidence"
    assert artifacts.lineage.validation_result == "schema_missing"
    assert artifacts.parameter_recovery_error.validation_state == "insufficient_evidence"
    assert artifacts.parameter_recovery_error.validation_result == "lineage_validation_failed"


def test_lineage_bundle_slots_mismatch_is_insufficient_evidence(tmp_path) -> None:
    _, analysis_dir = _fixture_dirs(tmp_path)
    lineage_path = analysis_dir / PAPER2_ACCEPTANCE_LINEAGE_MANIFEST_FILENAME
    payload = json.loads(lineage_path.read_text(encoding="utf-8"))
    payload["bundles"] = payload["bundles"][:-1]
    lineage_path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    artifacts = _validate_collection(analysis_dir)

    assert artifacts.lineage.validation_state == "insufficient_evidence"
    assert artifacts.lineage.validation_result == "lineage_bundle_slots_mismatch"
    assert artifacts.ranking_stability_table.validation_state == "insufficient_evidence"


def test_lineage_bundle_producer_id_mismatch_is_insufficient_evidence(tmp_path) -> None:
    _, analysis_dir = _fixture_dirs(tmp_path)
    collection_result = validate_collection_root(analysis_dir, bundle_roots=_bundle_roots(analysis_dir))
    lineage_path = analysis_dir / PAPER2_ACCEPTANCE_LINEAGE_MANIFEST_FILENAME
    collection_path = analysis_dir / PAPER2_ACCEPTANCE_INPUT_MANIFEST_FILENAME
    payload = json.loads(lineage_path.read_text(encoding="utf-8"))
    collection_payload = json.loads(collection_path.read_text(encoding="utf-8"))
    payload["bundles"][1]["producer_id"] = "myopia_twin.cli.run_paper2_analysis"
    collection_payload["bundles"][1]["producer_id"] = "myopia_twin.cli.run_paper2_analysis"
    _sync_lineage_collection_hashes(
        collection_path=collection_path,
        lineage_path=lineage_path,
        collection_payload=collection_payload,
        lineage_payload=payload,
    )

    lineage = validate_collection_lineage(
        analysis_dir,
        collection_result=collection_result,
        bundle_roots=_bundle_roots(analysis_dir),
    )

    assert lineage.validation_state == "insufficient_evidence"
    assert lineage.validation_result == "lineage_bundle_metadata_mismatch"
    assert lineage.failure_reason == "ranking_bundle:producer_id_mismatch"


def test_lineage_run_id_mismatch_is_insufficient_evidence(tmp_path) -> None:
    _, analysis_dir = _fixture_dirs(tmp_path)
    collection_result = validate_collection_root(analysis_dir, bundle_roots=_bundle_roots(analysis_dir))
    lineage_path = analysis_dir / PAPER2_ACCEPTANCE_LINEAGE_MANIFEST_FILENAME
    collection_path = analysis_dir / PAPER2_ACCEPTANCE_INPUT_MANIFEST_FILENAME
    payload = json.loads(lineage_path.read_text(encoding="utf-8"))
    collection_payload = json.loads(collection_path.read_text(encoding="utf-8"))
    payload["bundles"][2]["run_id"] = "run-mismatch"
    collection_payload["bundles"][2]["run_id"] = "run-mismatch"
    _sync_lineage_collection_hashes(
        collection_path=collection_path,
        lineage_path=lineage_path,
        collection_payload=collection_payload,
        lineage_payload=payload,
    )

    lineage = validate_collection_lineage(
        analysis_dir,
        collection_result=collection_result,
        bundle_roots=_bundle_roots(analysis_dir),
    )

    assert lineage.validation_state == "insufficient_evidence"
    assert lineage.validation_result == "lineage_bundle_metadata_mismatch"
    assert lineage.failure_reason == "synthetic_recovery_bundle:run_id_mismatch"


def test_lineage_source_revision_mixed_state_is_visible(tmp_path) -> None:
    _, analysis_dir = _fixture_dirs(tmp_path)
    analysis_provenance_path = _analysis_bundle_dir(analysis_dir) / "artifact_bundle_provenance.json"
    analysis_payload = json.loads(analysis_provenance_path.read_text(encoding="utf-8"))
    analysis_payload["source_context"]["source_revision_state"] = "available"
    analysis_payload["source_context"]["source_revision"] = "rev-001"
    analysis_provenance_path.write_text(json.dumps(analysis_payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    from myopia_twin.paper2.acceptance_input_assembler import assemble_paper2_acceptance_input

    assemble_paper2_acceptance_input(
        analysis_bundle=_analysis_bundle_dir(analysis_dir),
        ranking_bundle=_ranking_bundle_dir(analysis_dir),
        synthetic_recovery_bundle=_synthetic_recovery_bundle_dir(analysis_dir),
        output_root=analysis_dir,
        force_overwrite=True,
    )

    artifacts = _validate_collection(analysis_dir)

    assert artifacts.lineage.validation_state == "valid"
    assert (
        artifacts.lineage.coherence_assertions["source_revision_coherence_state"]
        == "mixed_available_unavailable"
    )


def test_bundle_contract_id_not_resolvable_from_registry_is_insufficient_evidence(tmp_path) -> None:
    _, analysis_dir = _fixture_dirs(tmp_path)
    manifest_path = analysis_dir / PAPER2_ACCEPTANCE_INPUT_MANIFEST_FILENAME
    payload = json.loads(manifest_path.read_text(encoding="utf-8"))
    payload["bundles"][1]["bundle_contract_id"] = "paper2.unknown_bundle_contract.v1"
    manifest_path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    artifacts = _validate_collection(analysis_dir)

    assert artifacts.collection.validation_state == "insufficient_evidence"
    assert artifacts.collection.validation_result == "bundle_registry_entry_missing"


def test_collection_bundle_kind_mismatch_is_insufficient_evidence(tmp_path) -> None:
    _, analysis_dir = _fixture_dirs(tmp_path)
    manifest_path = analysis_dir / PAPER2_ACCEPTANCE_INPUT_MANIFEST_FILENAME
    payload = json.loads(manifest_path.read_text(encoding="utf-8"))
    payload["bundles"][2]["bundle_kind"] = "paper2_wrong_bundle_kind"
    manifest_path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    artifacts = _validate_collection(analysis_dir)

    assert artifacts.collection.validation_state == "insufficient_evidence"
    assert artifacts.collection.validation_result == "bundle_kind_mismatch"


def test_duplicate_bundle_slot_is_insufficient_evidence(tmp_path) -> None:
    _, analysis_dir = _fixture_dirs(tmp_path)
    manifest_path = analysis_dir / PAPER2_ACCEPTANCE_INPUT_MANIFEST_FILENAME
    payload = json.loads(manifest_path.read_text(encoding="utf-8"))
    payload["bundles"][1]["bundle_slot"] = payload["bundles"][0]["bundle_slot"]
    manifest_path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    artifacts = _validate_collection(analysis_dir)

    assert artifacts.collection.validation_state == "insufficient_evidence"
    assert artifacts.collection.validation_result == "duplicate_bundle_slot"


def test_required_bundle_missing_is_explicit_missing_artifact(tmp_path) -> None:
    _, analysis_dir = _fixture_dirs(tmp_path)
    (_ranking_bundle_dir(analysis_dir) / "ranking_stability_table.csv").unlink()

    artifacts = _validate_collection(analysis_dir)

    assert artifacts.collection.validation_state == "valid"
    assert artifacts.ranking_stability_table.validation_state == "missing_artifact"


def test_legacy_flat_fallback_remains_explicit_and_conservative(tmp_path) -> None:
    analysis_dir = tmp_path / "legacy_flat"
    analysis_dir.mkdir()
    (analysis_dir / "bootstrap_settings_manifest.json").write_text(
        json.dumps({"settings": {"replicates": 16, "random_seed": 7}}, indent=2) + "\n",
        encoding="utf-8",
    )
    (analysis_dir / "profile_likelihood_settings_manifest.json").write_text(
        json.dumps({"settings": {"flat_gap_ratio": 0.05}}, indent=2) + "\n",
        encoding="utf-8",
    )
    _write_csv(
        analysis_dir / "al_forecast_metrics.csv",
        [
            "metric",
            "analysis_track",
            "regime",
            "horizon_months",
            "device_stratum",
            "cycloplegia_stratum",
            "ortho_k_stratum",
            "sample_count",
            "mean_absolute_error",
            "bootstrap_mean_absolute_error",
            "bootstrap_min_absolute_error",
            "bootstrap_max_absolute_error",
        ],
        [],
    )
    _write_csv(
        analysis_dir / "se_forecast_metrics.csv",
        [
            "metric",
            "analysis_track",
            "regime",
            "horizon_months",
            "device_stratum",
            "cycloplegia_stratum",
            "ortho_k_stratum",
            "sample_count",
            "mean_absolute_error",
            "bootstrap_mean_absolute_error",
            "bootstrap_min_absolute_error",
            "bootstrap_max_absolute_error",
        ],
        [],
    )
    _write_csv(
        analysis_dir / "low_confidence_summary.csv",
        [
            "analysis_track",
            "regime",
            "horizon_months",
            "device_stratum",
            "cycloplegia_stratum",
            "ortho_k_stratum",
            "sample_count",
            "low_confidence_count",
            "low_confidence_rate",
            "bootstrap_mean_rate",
            "bootstrap_min_rate",
            "bootstrap_max_rate",
        ],
        [],
    )
    _write_csv(
        analysis_dir / "identifiability_summary.csv",
        [
            "patient_id",
            "eye",
            "regime",
            "training_end_visit_index",
            "analysis_object",
            "name",
            "horizon_months",
            "device_stratum",
            "cycloplegia_stratum",
            "ortho_k_stratum",
            "classification",
            "best_value",
            "lower_gap_ratio",
            "upper_gap_ratio",
            "low_confidence_reasons",
            "identifiability_warnings",
        ],
        [],
    )

    artifacts = validate_acceptance_snapshot_artifacts(
        bootstrap_settings_manifest_path=analysis_dir / "bootstrap_settings_manifest.json",
        profile_likelihood_settings_manifest_path=analysis_dir / "profile_likelihood_settings_manifest.json",
        al_forecast_metrics_path=analysis_dir / "al_forecast_metrics.csv",
        se_forecast_metrics_path=analysis_dir / "se_forecast_metrics.csv",
        low_confidence_summary_path=analysis_dir / "low_confidence_summary.csv",
        identifiability_summary_path=analysis_dir / "identifiability_summary.csv",
        ranking_stability_table_path=analysis_dir / "ranking_stability_table.csv",
        ranking_block_reasons_path=analysis_dir / "ranking_block_reasons.csv",
        treatment_provenance_manifest_path=analysis_dir / "treatment_provenance_manifest.json",
        parameter_recovery_error_path=analysis_dir / "parameter_recovery_error.csv",
        synthetic_recovery_results_path=analysis_dir / "synthetic_recovery_results.csv",
        recovery_block_reasons_path=analysis_dir / "recovery_block_reasons.csv",
        replay_design_manifest_path=analysis_dir / "replay_design_manifest.json",
        synthetic_truth_manifest_path=analysis_dir / "synthetic_truth_manifest.json",
    )

    assert artifacts.collection.validation_state == "valid"
    assert artifacts.collection.validation_result == "legacy_flat_fallback"
    assert artifacts.ranking_stability_table.validation_state == "missing_artifact"


def test_aggregated_extra_consumed_subdirs_without_root_manifest_do_not_fallback_silently(tmp_path) -> None:
    _, analysis_dir = _fixture_dirs(tmp_path)
    (analysis_dir / PAPER2_ACCEPTANCE_INPUT_MANIFEST_FILENAME).unlink()

    artifacts = _validate_collection(analysis_dir)

    assert artifacts.collection.validation_result == "collection_manifest_missing"
    assert artifacts.collection.validation_state == "insufficient_evidence"
