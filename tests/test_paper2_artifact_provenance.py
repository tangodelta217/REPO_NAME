from __future__ import annotations

import json

import myopia_twin.paper2.artifact_contracts as artifact_contracts
from myopia_twin.paper2.artifact_contracts import clear_schema_contract_caches, validate_csv_artifact
from tests.test_paper2_acceptance_snapshot import (
    _analysis_bundle_dir,
    _fixture_dirs,
    _ranking_bundle_dir,
)


def test_valid_provenance_sidecar_is_accepted_and_hash_is_recorded(tmp_path) -> None:
    _, analysis_dir = _fixture_dirs(tmp_path)

    result = validate_csv_artifact(
        _analysis_bundle_dir(analysis_dir) / "al_forecast_metrics.csv",
        "al_forecast_metrics",
    )

    assert result.validation_state == "valid"
    assert result.output_sha256 is not None
    assert len(result.output_sha256) == 64
    assert result.producer_id == "myopia_twin.cli.run_paper2_analysis"
    assert result.source_revision_state == "unavailable"
    assert result.bundle_contract_id == "paper2.analysis_bundle_contract.v1"


def test_missing_provenance_sidecar_is_insufficient_evidence(tmp_path) -> None:
    _, analysis_dir = _fixture_dirs(tmp_path)
    (_analysis_bundle_dir(analysis_dir) / "artifact_bundle_provenance.json").unlink()

    result = validate_csv_artifact(
        _analysis_bundle_dir(analysis_dir) / "low_confidence_summary.csv",
        "low_confidence_summary",
    )

    assert result.validation_state == "insufficient_evidence"
    assert result.validation_result == "bundle_validation_failed"


def test_missing_provenance_schema_is_insufficient_evidence(tmp_path, monkeypatch) -> None:
    _, analysis_dir = _fixture_dirs(tmp_path)
    clear_schema_contract_caches()
    monkeypatch.setattr(
        artifact_contracts,
        "_PROVENANCE_SCHEMA_FILE",
        "provenance/does_not_exist.schema.json",
    )
    clear_schema_contract_caches()
    try:
        result = validate_csv_artifact(
            _ranking_bundle_dir(analysis_dir) / "ranking_block_reasons.csv",
            "ranking_block_reasons",
        )
    finally:
        clear_schema_contract_caches()

    assert result.validation_state == "insufficient_evidence"
    assert result.validation_result == "bundle_validation_failed"


def test_invalid_provenance_sidecar_degrades_to_insufficient_evidence(tmp_path) -> None:
    _, analysis_dir = _fixture_dirs(tmp_path)
    provenance_path = _ranking_bundle_dir(analysis_dir) / "artifact_bundle_provenance.json"
    provenance_path.write_text(
        json.dumps({"bundle_kind": "broken"}, indent=2) + "\n",
        encoding="utf-8",
    )

    result = validate_csv_artifact(
        _ranking_bundle_dir(analysis_dir) / "ranking_stability_table.csv",
        "ranking_stability_table",
    )

    assert result.validation_state == "insufficient_evidence"
    assert result.validation_result == "bundle_validation_failed"
