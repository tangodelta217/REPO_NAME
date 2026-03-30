from __future__ import annotations

from myopia_twin.analysis.parameter_recovery import run_parameter_recovery_analysis
from myopia_twin.paper2.replay_design import build_replay_design
from myopia_twin.paper2.synthetic_replay import generate_synthetic_replay

from tests.paper2_cohort_fixture import make_recovery_cohort_freeze


def _analysis_fixture(tmp_path):
    freeze_dir = make_recovery_cohort_freeze(tmp_path)
    design = build_replay_design(cohort_freeze_dir=freeze_dir)
    output_dir = tmp_path / "analysis"
    design.write_output_dir(output_dir)
    synthetic = generate_synthetic_replay(replay_design=design, output_dir=output_dir, replicates=2, seed=7)
    synthetic.write_output_dir(output_dir)
    return run_parameter_recovery_analysis(synthetic_output_dir=output_dir)


def test_parameter_recovery_analysis_emits_evaluable_and_blocked_rows_by_track_and_device(tmp_path) -> None:
    result_rows, table_rows, block_rows = _analysis_fixture(tmp_path)

    same_device_row = next(
        row
        for row in table_rows
        if row["analysis_track"] == "primary_D"
        and row["regime"] == "D"
        and row["horizon_months"] == 12
        and row["device_stratum"] == "same_device"
    )
    harmonized_row = next(
        row
        for row in table_rows
        if row["analysis_track"] == "primary_D"
        and row["regime"] == "D"
        and row["horizon_months"] == 12
        and row["device_stratum"] == "harmonized_device"
    )
    mixed_row = next(
        row
        for row in table_rows
        if row["analysis_track"] == "primary_D"
        and row["regime"] == "D"
        and row["horizon_months"] == 12
        and row["device_stratum"] == "mixed_unharmonized"
    )
    c_row = next(
        row
        for row in table_rows
        if row["analysis_track"] == "sensitivity_only"
        and row["regime"] == "C"
        and row["horizon_months"] == 12
        and row["device_stratum"] == "same_device"
    )

    assert same_device_row["evaluable_count"] > 0
    assert harmonized_row["evaluable_count"] > 0
    assert mixed_row["sample_count"] > 0
    assert mixed_row["evaluable_count"] == 0
    assert mixed_row["blocked_count"] == mixed_row["sample_count"]
    assert c_row["evaluable_count"] > 0
    assert any(row["recovery_support_status"] == "evaluable" for row in result_rows)
    assert any(row["recovery_support_status"] == "blocked" for row in result_rows)
    assert any(row["recovery_block_reason"] == "blocked_mixed_unharmonized" for row in block_rows)
    assert any(
        row["recovery_block_reason"] in {"blocked_no_treatment_provenance", "blocked_ortho_k_not_unlock_eligible"}
        for row in block_rows
    )
