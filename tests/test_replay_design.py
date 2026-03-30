from __future__ import annotations

import json

from myopia_twin.paper2.replay_design import build_replay_design

from tests.paper2_cohort_fixture import make_recovery_cohort_freeze


def test_replay_design_is_deterministic_and_keeps_strata_explicit(tmp_path) -> None:
    freeze_dir = make_recovery_cohort_freeze(tmp_path)

    left = build_replay_design(cohort_freeze_dir=freeze_dir)
    right = build_replay_design(cohort_freeze_dir=freeze_dir)

    assert [item.to_json_dict() for item in left.templates] == [item.to_json_dict() for item in right.templates]
    assert list(left.replay_design_cells) == list(right.replay_design_cells)
    assert json.dumps(left.replay_design_manifest, sort_keys=True) == json.dumps(
        right.replay_design_manifest,
        sort_keys=True,
    )

    same_device_row = next(
        row
        for row in left.replay_design_cells
        if row["analysis_track"] == "primary_D"
        and row["regime"] == "D"
        and row["horizon_months"] == 12
        and row["device_stratum"] == "same_device"
        and row["cycloplegia_stratum"] == "cycloplegic_canonical"
        and row["ortho_k_stratum"] == "no_current_or_recent_ortho_k"
    )
    harmonized_row = next(
        row
        for row in left.replay_design_cells
        if row["analysis_track"] == "primary_D"
        and row["regime"] == "D"
        and row["horizon_months"] == 12
        and row["device_stratum"] == "harmonized_device"
        and row["cycloplegia_stratum"] == "cycloplegic_canonical"
        and row["ortho_k_stratum"] == "no_current_or_recent_ortho_k"
    )
    mixed_row = next(
        row
        for row in left.replay_design_cells
        if row["analysis_track"] == "primary_D"
        and row["regime"] == "D"
        and row["horizon_months"] == 12
        and row["device_stratum"] == "mixed_unharmonized"
        and row["cycloplegia_stratum"] == "cycloplegic_canonical"
        and row["ortho_k_stratum"] == "no_current_or_recent_ortho_k"
    )
    empty_row = next(
        row
        for row in left.replay_design_cells
        if row["analysis_track"] == "primary_D"
        and row["regime"] == "A"
        and row["horizon_months"] == 12
        and row["device_stratum"] == "same_device"
        and row["cycloplegia_stratum"] == "cycloplegic_canonical"
        and row["ortho_k_stratum"] == "no_current_or_recent_ortho_k"
    )

    assert same_device_row["template_count"] > 0
    assert same_device_row["fit_template_eligible_count"] > 0
    assert harmonized_row["template_count"] > 0
    assert harmonized_row["fit_template_eligible_count"] > 0
    assert mixed_row["template_count"] > 0
    assert mixed_row["fit_template_eligible_count"] == 0
    assert mixed_row["blocked_template_count"] == mixed_row["template_count"]
    assert empty_row["empty_stratum"] is True
    assert left.replay_design_manifest["invariants"]["mixed_unharmonized_not_fit_template_eligible"] is True
