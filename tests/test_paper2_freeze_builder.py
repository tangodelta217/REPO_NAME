from __future__ import annotations

from pathlib import Path

from myopia_twin.io.pilot_bundle_builder import build_patient_longitudinal_bundle
from myopia_twin.paper2.freeze_builder import build_paper2_freeze


def _example_bundle() -> Path:
    return Path(__file__).resolve().parents[1] / "examples" / "raw_pilot_bundle_example"


def _example_raw_manifest() -> Path:
    return _example_bundle() / "raw_bundle_manifest.json"


def _canonical_artifacts(tmp_path) -> tuple[Path, Path, Path, Path]:
    output_dir = tmp_path / "canonical"
    build_patient_longitudinal_bundle(_example_bundle()).write_output_dir(output_dir)
    return (
        output_dir / "patient_longitudinal.json",
        output_dir / "qc_summary.json",
        output_dir / "blocked_cases.json",
        output_dir / "provenance_manifest.json",
    )


def test_build_paper2_freeze_emits_deterministic_tables_and_manifest(tmp_path) -> None:
    patient_path, qc_path, blocked_path, provenance_path = _canonical_artifacts(tmp_path)

    first = build_paper2_freeze(
        patient_longitudinal_path=patient_path,
        qc_summary_path=qc_path,
        blocked_cases_path=blocked_path,
        provenance_manifest_path=provenance_path,
        raw_manifest_paths=(_example_raw_manifest(),),
        freeze_label="demo-freeze",
    )
    second = build_paper2_freeze(
        patient_longitudinal_path=patient_path,
        qc_summary_path=qc_path,
        blocked_cases_path=blocked_path,
        provenance_manifest_path=provenance_path,
        raw_manifest_paths=(_example_raw_manifest(),),
        freeze_label="demo-freeze",
    )

    assert first.adjudication_table_rows == second.adjudication_table_rows
    assert first.analysis_population_table_rows == second.analysis_population_table_rows
    assert first.exclusion_log_rows == second.exclusion_log_rows
    assert first.freeze_manifest == second.freeze_manifest

    assert first.freeze_manifest["counts"]["raw_manifest_count"] == 1
    assert first.freeze_manifest["counts"]["visit_adjudications"] == 3
    assert first.freeze_manifest["counts"]["eye_series_adjudications"] == 2
    assert first.freeze_manifest["counts"]["horizon_cell_adjudications"] == 6
    assert first.freeze_manifest["counts"]["metric_analysis_adjudications"] == 42
    assert first.freeze_manifest["global_flags"]["empty_strata_not_collapsed"] is True

    populated_row = next(
        row
        for row in first.analysis_population_table_rows
        if row["metric"] == "AL_forecast_MAE_mm"
        and row["analysis_track"] == "scientific"
        and row["regime"] == "D"
        and row["horizon_months"] == 12
        and row["device_stratum"] == "same_device"
        and row["cycloplegia_stratum"] == "noncanonical"
        and row["ortho_k_stratum"] == "ortho_k_blocked_from_unlock"
    )
    empty_row = next(
        row
        for row in first.analysis_population_table_rows
        if row["metric"] == "AL_forecast_MAE_mm"
        and row["analysis_track"] == "scientific"
        and row["regime"] == "A"
        and row["horizon_months"] == 36
        and row["device_stratum"] == "same_device"
        and row["cycloplegia_stratum"] == "cycloplegic_canonical"
        and row["ortho_k_stratum"] == "no_current_or_recent_ortho_k"
    )

    assert populated_row["included_descriptive_only_count"] == 2
    assert populated_row["total_count"] == 2
    assert populated_row["empty_stratum"] is False
    assert empty_row["total_count"] == 0
    assert empty_row["empty_stratum"] is True


def test_build_paper2_freeze_writes_expected_output_files(tmp_path) -> None:
    patient_path, qc_path, blocked_path, provenance_path = _canonical_artifacts(tmp_path)
    freeze = build_paper2_freeze(
        patient_longitudinal_path=patient_path,
        qc_summary_path=qc_path,
        blocked_cases_path=blocked_path,
        provenance_manifest_path=provenance_path,
        raw_manifest_paths=(_example_raw_manifest(),),
        freeze_label="write-freeze",
    )

    output_dir = tmp_path / "freeze"
    freeze.write_output_dir(output_dir)

    assert (output_dir / "adjudication_table.csv").exists()
    assert (output_dir / "analysis_population_table.csv").exists()
    assert (output_dir / "exclusion_log.csv").exists()
    assert (output_dir / "freeze_manifest.json").exists()
