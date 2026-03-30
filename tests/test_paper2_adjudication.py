from __future__ import annotations

from pathlib import Path

from myopia_twin.io.pilot_bundle_builder import build_patient_longitudinal_bundle
from myopia_twin.paper2.adjudication import (
    adjudicate_horizon_cell,
    adjudicate_metric_analysis_sets,
    adjudicate_visit,
)
from myopia_twin.paper2.strata import HorizonCell


def _example_bundle() -> Path:
    return Path(__file__).resolve().parents[1] / "examples" / "raw_pilot_bundle_example"


def _unlock_eligible_d_cell(*, confidence_flags: tuple[str, ...] = ()) -> HorizonCell:
    return HorizonCell(
        patient_id="demo-raw-001",
        eye="OD",
        regime="D",
        horizon_months=12,
        available=True,
        device_stratum="same_device",
        cycloplegia_stratum="cycloplegic_canonical",
        ortho_k_stratum="no_current_or_recent_ortho_k",
        fit_supported=True,
        unsupported_reason=None,
        confidence_flags=confidence_flags,
        outcome_visit_index=2,
        source_visit_indices=(0, 1, 2),
    )


def test_adjudicate_visit_marks_blocked_qc_as_descriptive_only() -> None:
    outputs = build_patient_longitudinal_bundle(_example_bundle())
    blocked_visit = next(item for item in outputs.qc_summary["visits"] if item["status"] == "block")

    record = adjudicate_visit(blocked_visit, patient_id="demo-raw-001")

    assert record.status == "included_descriptive_only"
    assert set(record.reason_codes) >= {
        "cycloplegia_incomplete",
        "noncanonical_refraction",
        "ortho_k_optical_contamination",
        "washout_incomplete",
    }


def test_adjudicate_horizon_cell_enforces_mixed_unharmonized_and_global_exclusions() -> None:
    mixed_cell = HorizonCell(
        patient_id="demo-raw-001",
        eye="OD",
        regime="D",
        horizon_months=12,
        available=True,
        device_stratum="mixed_unharmonized",
        cycloplegia_stratum="cycloplegic_canonical",
        ortho_k_stratum="no_current_or_recent_ortho_k",
        fit_supported=True,
        unsupported_reason=None,
        confidence_flags=(),
        outcome_visit_index=2,
        source_visit_indices=(0, 1, 2),
    )

    mixed_status = adjudicate_horizon_cell(mixed_cell, source_visit_ids=("V1", "V2", "V3"))
    excluded_status = adjudicate_horizon_cell(
        mixed_cell,
        phi_contamination=True,
        source_visit_ids=("V1", "V2", "V3"),
    )

    assert mixed_status.status == "included_descriptive_only"
    assert mixed_status.reason_codes == ("mixed_unharmonized_device",)
    assert excluded_status.status == "excluded_from_unlock_dataset"
    assert excluded_status.reason_codes == ("phi_contamination_detected",)


def test_adjudicate_metric_analysis_sets_emits_unlock_tracks_for_eligible_d_cell() -> None:
    cell = _unlock_eligible_d_cell()
    horizon_status = adjudicate_horizon_cell(cell, source_visit_ids=("V1", "V2", "V3"))

    records = adjudicate_metric_analysis_sets(cell, horizon_status=horizon_status, source_visit_ids=("V1", "V2", "V3"))
    status_by_metric_track = {
        (record.metric, record.analysis_track): record.status
        for record in records
    }

    assert len(records) == 7
    assert status_by_metric_track[("parameter_recovery_error", "synthetic_replay_required")] == "blocked_pending_adjudication"
    assert status_by_metric_track[("AL_forecast_MAE_mm", "scientific")] == "included_for_unlock"
    assert status_by_metric_track[("SE_forecast_MAE_D", "scientific")] == "included_for_unlock"
    assert status_by_metric_track[("ranking_stability", "primary_D")] == "included_for_unlock"
    assert status_by_metric_track[("ranking_stability", "sensitivity_only")] == "included_for_unlock"
    assert status_by_metric_track[("low_confidence_rate", "operational")] == "included_for_unlock"
    assert status_by_metric_track[("low_confidence_rate", "scientific")] == "included_for_unlock"


def test_adjudicate_metric_analysis_sets_keeps_weak_d_in_primary_descriptive_and_sensitivity_unlock() -> None:
    cell = _unlock_eligible_d_cell(
        confidence_flags=("xi_not_supported_without_treatment_variation",),
    )
    horizon_status = adjudicate_horizon_cell(cell, source_visit_ids=("V1", "V2", "V3"))

    records = adjudicate_metric_analysis_sets(cell, horizon_status=horizon_status, source_visit_ids=("V1", "V2", "V3"))
    lookup = {(record.metric, record.analysis_track): record for record in records}

    assert lookup[("ranking_stability", "primary_D")].status == "included_descriptive_only"
    assert lookup[("ranking_stability", "primary_D")].reason_codes == (
        "xi_not_supported_without_treatment_variation",
    )
    assert lookup[("ranking_stability", "sensitivity_only")].status == "included_for_unlock"


def test_adjudicate_metric_analysis_sets_propagates_global_block_to_all_tracks() -> None:
    cell = _unlock_eligible_d_cell()
    horizon_status = adjudicate_horizon_cell(
        cell,
        adjudication_complete=False,
        source_visit_ids=("V1", "V2", "V3"),
    )

    records = adjudicate_metric_analysis_sets(
        cell,
        horizon_status=horizon_status,
        adjudication_complete=False,
        source_visit_ids=("V1", "V2", "V3"),
    )

    assert {(record.metric, record.analysis_track) for record in records} == {
        ("parameter_recovery_error", "synthetic_replay_required"),
        ("AL_forecast_MAE_mm", "scientific"),
        ("SE_forecast_MAE_D", "scientific"),
        ("ranking_stability", "primary_D"),
        ("ranking_stability", "sensitivity_only"),
        ("low_confidence_rate", "operational"),
        ("low_confidence_rate", "scientific"),
    }
    assert {record.status for record in records} == {"blocked_pending_adjudication"}
    assert {record.reason_codes for record in records} == {("freeze_adjudication_incomplete",)}
