from __future__ import annotations

from myopia_twin.paper2.cohort_freeze_builder import build_paper2_cohort_freeze
from myopia_twin.paper2.validation_splits import build_validation_splits

from tests.paper2_cohort_fixture import make_canonical_bundle, shift_bundle_baseline_date


def _cohort_freeze(tmp_path):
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
    bundle_c = make_canonical_bundle(
        bundles_dir,
        bundle_name="bundle_c",
        patient_id="patient-c",
        study_subject_id="SUBJ-C",
        site_id="SITE-A",
        visit_prefix="SITEA-W",
    )
    shift_bundle_baseline_date(bundle_a, "2026-01-15")
    shift_bundle_baseline_date(bundle_b, "2026-07-15")
    shift_bundle_baseline_date(bundle_c, "2027-01-15")

    manifest_path = tmp_path / "cohort_manifest.json"
    manifest_path.write_text(
        """{
  "freeze_scope": "transportability-demo",
  "baseline_period_mode": "quarter",
  "bundles": [
    {"bundle_dir": "%s"},
    {"bundle_dir": "%s"},
    {"bundle_dir": "%s"}
  ]
}
"""
        % (bundle_a, bundle_b, bundle_c),
        encoding="utf-8",
    )
    freeze_dir = tmp_path / "freeze"
    build_paper2_cohort_freeze(manifest_path=manifest_path, freeze_label="transportability-demo").write_output_dir(
        freeze_dir
    )
    return freeze_dir


def test_validation_splits_emit_temporal_and_iecv_folds_deterministically(tmp_path) -> None:
    freeze_dir = _cohort_freeze(tmp_path)

    first = build_validation_splits(
        cohort_freeze_dir=freeze_dir,
        split_policy="both",
        min_test_eye_series=1,
        min_site_clusters=2,
    )
    second = build_validation_splits(
        cohort_freeze_dir=freeze_dir,
        split_policy="both",
        min_test_eye_series=1,
        min_site_clusters=2,
    )

    assert first.validation_split_manifest == second.validation_split_manifest
    assert first.fold_rows == second.fold_rows
    assert [row["fold_id"] for row in first.fold_rows] == [
        "temporal-01",
        "temporal-02",
        "temporal-03",
        "iecv-site-01",
        "iecv-site-02",
    ]
    assert first.validation_split_manifest["fold_counts"]["temporal_holdout"] == 3
    assert first.validation_split_manifest["fold_counts"]["leave_one_site_cluster_out"] == 2

    temporal_first = first.fold_rows[0]
    assert temporal_first["test_scope"] == "2026-Q1"
    assert "empty_train_scope" in str(temporal_first["insufficiency_flags"])


def test_validation_splits_keep_insufficiency_visible_when_thresholds_not_met(tmp_path) -> None:
    freeze_dir = _cohort_freeze(tmp_path)
    outputs = build_validation_splits(
        cohort_freeze_dir=freeze_dir,
        split_policy="iecv",
        min_test_eye_series=10,
        min_site_clusters=3,
    )

    assert "insufficient_test_eye_series" in outputs.validation_split_manifest["insufficiency_flags"]
    assert "insufficient_site_clusters_for_iecv" in outputs.validation_split_manifest["insufficiency_flags"]
