from __future__ import annotations

from myopia_twin.analysis.ranking_stability import run_ranking_stability_analysis

from tests.paper2_cohort_fixture import make_ranking_cohort_freeze


def test_ranking_stability_analysis_keeps_tracks_and_device_strata_separate(tmp_path) -> None:
    freeze_dir = make_ranking_cohort_freeze(tmp_path)
    outputs = run_ranking_stability_analysis(cohort_freeze_dir=freeze_dir)
    repeated = run_ranking_stability_analysis(cohort_freeze_dir=freeze_dir)

    assert outputs.treatment_provenance_manifest == repeated.treatment_provenance_manifest
    assert outputs.replay_window_rows == repeated.replay_window_rows
    assert outputs.ranking_table_rows == repeated.ranking_table_rows
    assert outputs.ranking_block_reason_rows == repeated.ranking_block_reason_rows

    primary_same = next(
        row
        for row in outputs.ranking_table_rows
        if row["analysis_track"] == "primary_D"
        and row["regime"] == "D"
        and row["horizon_months"] == 12
        and row["device_stratum"] == "same_device"
    )
    primary_harmonized = next(
        row
        for row in outputs.ranking_table_rows
        if row["analysis_track"] == "primary_D"
        and row["regime"] == "D"
        and row["horizon_months"] == 12
        and row["device_stratum"] == "harmonized_device"
    )
    sensitivity_c = next(
        row
        for row in outputs.ranking_table_rows
        if row["analysis_track"] == "sensitivity_only"
        and row["regime"] == "C"
        and row["horizon_months"] == 12
        and row["device_stratum"] == "same_device"
    )
    blocked_36 = next(
        row
        for row in outputs.ranking_table_rows
        if row["analysis_track"] == "primary_D"
        and row["regime"] == "D"
        and row["horizon_months"] == 36
        and row["device_stratum"] == "same_device"
    )
    ortho_k_block = next(
        row
        for row in outputs.ranking_block_reason_rows
        if row["patient_id"] == "patient-d-orthok"
        and row["eye"] == "OD"
        and row["horizon_months"] == 12
    )

    assert primary_same["replay_window_count"] > 0
    assert primary_same["evaluable_window_count"] > 0
    assert primary_harmonized["replay_window_count"] > 0
    assert primary_harmonized["device_stratum"] == "harmonized_device"
    assert sensitivity_c["evaluable_window_count"] > 0
    assert blocked_36["no_evaluable_counterfactual_window_count"] > 0

    assert ortho_k_block["replay_eligibility_status"] == "blocked_ortho_k_not_unlock_eligible"
    assert ortho_k_block["no_evaluable_counterfactual_window"] is False
    assert "ortho_k_not_unlock_eligible" in str(ortho_k_block["reason_codes"])
