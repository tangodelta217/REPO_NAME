from __future__ import annotations

from myopia_twin.analysis.transportability import run_transportability_analysis
from myopia_twin.paper2.cohort_freeze_builder import build_paper2_cohort_freeze

from tests.paper2_cohort_fixture import make_canonical_bundle, shift_bundle_baseline_date


def _freeze_dir(tmp_path):
    bundles_dir = tmp_path / "bundles"
    bundle_a = make_canonical_bundle(
        bundles_dir,
        bundle_name="bundle_a",
        patient_id="patient-a",
        study_subject_id="SUBJ-A",
        site_id="SITE-A",
        visit_prefix="SITEA-V",
    )
    bundle_b = make_canonical_bundle(
        bundles_dir,
        bundle_name="bundle_b",
        patient_id="patient-b",
        study_subject_id="SUBJ-B",
        site_id="SITE-B",
        visit_prefix="SITEB-V",
    )
    shift_bundle_baseline_date(bundle_a, "2026-01-15")
    shift_bundle_baseline_date(bundle_b, "2026-07-15")
    manifest_path = tmp_path / "cohort_manifest.json"
    manifest_path.write_text(
        """{
  "freeze_scope": "transportability-demo",
  "baseline_period_mode": "quarter",
  "bundles": [
    {"bundle_dir": "%s"},
    {"bundle_dir": "%s"}
  ]
}
"""
        % (bundle_a, bundle_b),
        encoding="utf-8",
    )
    freeze_dir = tmp_path / "freeze"
    build_paper2_cohort_freeze(manifest_path=manifest_path, freeze_label="transportability-demo").write_output_dir(
        freeze_dir
    )
    return freeze_dir


def test_transportability_analysis_emits_low_confidence_rows_and_explicit_insufficiency(tmp_path) -> None:
    freeze_dir = _freeze_dir(tmp_path)
    outputs = run_transportability_analysis(
        cohort_freeze_dir=freeze_dir,
        split_policy="both",
        min_test_eye_series=1,
        min_site_clusters=2,
    )

    low_conf_row = next(
        row
        for row in outputs.temporal_validation_rows
        if row["metric"] == "low_confidence_rate"
        and row["analysis_track"] == "operational"
        and row["regime"] == "D"
        and row["horizon_months"] == 0
        and row["device_stratum"] == "same_device"
        and row["sample_count_test"] > 0
    )
    al_mixed_row = next(
        row
        for row in outputs.iecv_validation_rows
        if row["metric"] == "AL_forecast_MAE_mm"
        and row["analysis_track"] == "scientific"
        and row["regime"] == "D"
        and row["horizon_months"] == 12
        and row["device_stratum"] == "mixed_unharmonized"
    )
    heterogeneity_row = next(
        row
        for row in outputs.heterogeneity_summary_rows
        if row["metric"] == "low_confidence_rate"
        and row["analysis_track"] == "operational"
        and row["regime"] == "D"
        and row["horizon_months"] == 0
        and row["device_stratum"] == "same_device"
    )

    assert low_conf_row["estimate"] is not None
    assert al_mixed_row["sample_count_test"] == 0
    assert "mixed_unharmonized_not_fit_dependent_eligible" in str(al_mixed_row["insufficiency_flags"])
    assert heterogeneity_row["fold_count"] > 0
    assert "no_model_updating" not in str(heterogeneity_row["insufficiency_flags"])
