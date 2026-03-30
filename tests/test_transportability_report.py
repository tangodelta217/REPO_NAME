from __future__ import annotations

from myopia_twin.analysis.transportability import run_transportability_analysis
from myopia_twin.paper2.cohort_freeze_builder import build_paper2_cohort_freeze
from myopia_twin.report.paper2_transportability_report import build_paper2_transportability_report

from tests.paper2_cohort_fixture import make_canonical_bundle, shift_bundle_baseline_date


def test_transportability_report_includes_freeze_policy_and_limitations(tmp_path) -> None:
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

    outputs = run_transportability_analysis(
        cohort_freeze_dir=freeze_dir,
        split_policy="both",
        min_test_eye_series=1,
        min_site_clusters=2,
    )
    manifest = outputs.validation_split_outputs.validation_split_manifest
    report = build_paper2_transportability_report(
        cohort_freeze_identifier=str(manifest["cohort_freeze_identifier"]),
        validation_split_manifest=manifest,
        fold_rows=list(outputs.validation_split_outputs.fold_rows),
        temporal_validation_rows=list(outputs.temporal_validation_rows),
        iecv_validation_rows=list(outputs.iecv_validation_rows),
        heterogeneity_summary_rows=list(outputs.heterogeneity_summary_rows),
    )

    assert "research_use_only_not_validated_for_care" in report
    assert "transportability-demo" in report
    assert "validation_split_policy" in report
    assert "Fold Inventory" in report
    assert "Heterogeneity Summary" in report
    assert "no_model_updating_no_recalibration_no_threshold_comparison" in report
