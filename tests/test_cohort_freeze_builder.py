from __future__ import annotations

from myopia_twin.paper2.cohort_freeze_builder import build_paper2_cohort_freeze

from tests.paper2_cohort_fixture import make_canonical_bundle


def test_build_paper2_cohort_freeze_emits_deterministic_indices_and_denominators(tmp_path) -> None:
    bundles_dir = tmp_path / "bundles"
    make_canonical_bundle(
        bundles_dir,
        bundle_name="bundle_a",
        patient_id="patient-a",
        study_subject_id="SUBJ-A",
        site_id="SITE-A",
        visit_prefix="SITEA-V",
    )
    make_canonical_bundle(
        bundles_dir,
        bundle_name="bundle_b",
        patient_id="patient-b",
        study_subject_id="SUBJ-B",
        site_id="SITE-B",
        visit_prefix="SITEB-V",
    )

    first = build_paper2_cohort_freeze(input_dir=bundles_dir, freeze_label="cohort-demo")
    second = build_paper2_cohort_freeze(input_dir=bundles_dir, freeze_label="cohort-demo")

    assert first.patient_index_rows == second.patient_index_rows
    assert first.cluster_manifest_rows == second.cluster_manifest_rows
    assert first.adjudication_table_rows == second.adjudication_table_rows
    assert first.analysis_population_table_rows == second.analysis_population_table_rows
    assert first.denominator_summary_rows == second.denominator_summary_rows
    assert first.cohort_freeze_manifest == second.cohort_freeze_manifest

    assert first.cohort_freeze_manifest["counts"]["bundle_count"] == 2
    assert first.cohort_freeze_manifest["counts"]["patient_count"] == 2
    assert first.cohort_freeze_manifest["counts"]["site_cluster_count"] == 2
    assert [row["patient_id"] for row in first.patient_index_rows] == ["patient-a", "patient-b"]

    denominator_row = next(
        row
        for row in first.denominator_summary_rows
        if row["metric"] == "AL_forecast_MAE_mm"
        and row["analysis_track"] == "scientific"
        and row["regime"] == "D"
        and row["horizon_months"] == 12
        and row["device_stratum"] == "same_device"
        and row["cycloplegia_stratum"] == "noncanonical"
        and row["ortho_k_stratum"] == "ortho_k_blocked_from_unlock"
    )

    assert denominator_row["eye_series_count"] == 4
    assert denominator_row["patient_count"] == 2
    assert denominator_row["site_cluster_count"] == 2


def test_build_paper2_cohort_freeze_rejects_patient_and_visit_collisions(tmp_path) -> None:
    bundles_dir = tmp_path / "bundles"
    make_canonical_bundle(
        bundles_dir,
        bundle_name="bundle_a",
        patient_id="duplicate-patient",
        study_subject_id="SUBJ-A",
        site_id="SITE-A",
        visit_prefix="COLLIDE-V",
    )
    make_canonical_bundle(
        bundles_dir,
        bundle_name="bundle_b",
        patient_id="duplicate-patient",
        study_subject_id="SUBJ-B",
        site_id="SITE-B",
        visit_prefix="COLLIDE-V",
    )

    try:
        build_paper2_cohort_freeze(input_dir=bundles_dir, freeze_label="collision-demo")
    except ValueError as exc:
        message = str(exc)
    else:
        raise AssertionError("expected duplicate patient_id / visit_id validation to fail")

    assert "duplicate patient_id" in message or "duplicate visit_id" in message
