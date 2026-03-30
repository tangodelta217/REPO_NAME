from __future__ import annotations

from myopia_twin.paper2.observed_treatment_replay import build_observed_treatment_replay_windows
from myopia_twin.paper2.treatment_provenance import derive_treatment_provenance

from tests.paper2_cohort_fixture import make_ranking_cohort_freeze


def test_observed_treatment_replay_emits_explicit_eligibility_and_blocked_windows(tmp_path) -> None:
    freeze_dir = make_ranking_cohort_freeze(tmp_path)
    provenance = derive_treatment_provenance(freeze_dir)
    outputs = build_observed_treatment_replay_windows(provenance)

    same_window = next(
        row
        for row in outputs.rows
        if row.patient_id == "patient-d-same"
        and row.eye == "OD"
        and row.horizon_months == 12
    )
    harmonized_window = next(
        row
        for row in outputs.rows
        if row.patient_id == "patient-d-harmonized"
        and row.eye == "OD"
        and row.horizon_months == 12
    )
    ortho_k_window = next(
        row
        for row in outputs.rows
        if row.patient_id == "patient-d-orthok"
        and row.eye == "OD"
        and row.horizon_months == 12
    )
    empty_window = next(
        row
        for row in outputs.rows
        if row.patient_id == "patient-d-same"
        and row.eye == "OD"
        and row.horizon_months == 36
    )

    assert same_window.replay_eligibility_status == "replay_eligible"
    assert same_window.analysis_track == "primary_D"
    assert same_window.device_stratum == "same_device"

    assert harmonized_window.replay_eligibility_status == "replay_eligible"
    assert harmonized_window.device_stratum == "harmonized_device"

    assert ortho_k_window.replay_eligibility_status == "blocked_ortho_k_not_unlock_eligible"
    assert "ortho_k_not_unlock_eligible" in ortho_k_window.reason_codes

    assert empty_window.replay_eligibility_status == "blocked_no_evaluable_counterfactual_window"
    assert "no_evaluable_counterfactual_window" in empty_window.reason_codes
