from __future__ import annotations

from csv import DictReader
import json
from pathlib import Path

from jsonschema import Draft202012Validator

from myopia_twin.synthetic import (
    benchmark_dataset_config,
    build_benchmark_synthetic_dataset,
    build_demo_synthetic_dataset,
    build_synthetic_dataset,
    export_synthetic_dataset,
    synthetic_observed_visit_schema,
)


def test_demo_dataset_covers_all_regimes_and_forced_scenarios() -> None:
    dataset = build_demo_synthetic_dataset(seed=101)
    summary = dataset.summary()

    assert dataset.validation_report.passed is True
    assert summary["cohort_size"] == 6
    assert summary["regime_counts"] == {"A": 1, "B": 1, "C": 2, "D": 2}
    assert summary["scenario_counts"] == {
        "cessation_stress_test": 1,
        "observation_only": 1,
        "ortho_k_recent_washout": 1,
        "stable_spectacles": 1,
        "stabilized_post_ortho_k": 1,
        "switch_atropine_to_soft_cl": 1,
    }
    assert {"design_choice", "evidence_backed", "synthetic_assumption"} == set(
        summary["field_provenance_classes"]
    )


def test_benchmark_dataset_is_reproducible_for_same_seed() -> None:
    first = build_benchmark_synthetic_dataset(seed=202)
    second = build_benchmark_synthetic_dataset(seed=202)

    assert first.summary() == second.summary()
    first_month = first.patients[0].eyes[0].latent_months[0]
    second_month = second.patients[0].eyes[0].latent_months[0]
    assert first_month.to_json_dict() == second_month.to_json_dict()


def test_recent_ortho_k_visit_blocks_ser_and_native_k_use() -> None:
    dataset = build_demo_synthetic_dataset(seed=101)
    ortho_k_patient = next(
        patient for patient in dataset.patients if patient.scenario_name == "ortho_k_recent_washout"
    )
    blocked_visit = next(
        visit
        for eye in ortho_k_patient.eyes
        for visit in eye.observed_visits
        if visit.observation_bundle.ortho_k_policy.phase in {"on_treatment", "early_washout", "unresolved_washout"}
    )

    result = blocked_visit.observation_bundle.observation_result

    assert result.spherical_equivalent.observation_class == "SER_ORTHO_K_CONTAMINATED"
    assert result.spherical_equivalent.fit_value is None
    assert result.keratometry.fit_value is None
    assert blocked_visit.observation_bundle.ortho_k_policy.can_use_ser_as_native is False
    assert blocked_visit.observation_bundle.ortho_k_policy.can_use_k_as_native is False


def test_stabilized_post_ortho_k_restores_native_refractive_canonicality() -> None:
    dataset = build_demo_synthetic_dataset(seed=101)
    stabilized_patient = next(
        patient for patient in dataset.patients if patient.scenario_name == "stabilized_post_ortho_k"
    )
    supported_visit = next(
        visit
        for eye in stabilized_patient.eyes
        for visit in eye.observed_visits
        if visit.observation_bundle.ortho_k_policy.phase == "stabilized_off_treatment"
    )

    assert supported_visit.observation_bundle.ortho_k_policy.can_use_ser_as_native is True
    assert supported_visit.observation_bundle.ortho_k_policy.can_use_k_as_native is True
    assert supported_visit.observation_bundle.observation_result.spherical_equivalent.observation_class in {
        "SER_CYCLO_CANONICAL",
        "SER_NONCYCLO",
    }


def test_export_bundle_writes_required_files_and_schema_validates_jsonl(tmp_path: Path) -> None:
    dataset = build_demo_synthetic_dataset(seed=101)
    manifest = export_synthetic_dataset(dataset, tmp_path)

    expected_names = {
        "DATA_CARD.md",
        "latent_months.parquet",
        "observed_visits.jsonl",
        "observed_visits.parquet",
        "synthetic_dataset_summary.json",
        "synthetic_long.csv",
        "synthetic_observed_visit.schema.json",
    }
    assert expected_names == {path.name for path in tmp_path.iterdir()}
    assert set(manifest) == {
        "data_card_md",
        "latent_parquet",
        "long_csv",
        "observed_parquet",
        "schema_json",
        "summary_json",
        "visits_jsonl",
    }

    schema = json.loads((tmp_path / "synthetic_observed_visit.schema.json").read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema)
    first_record = json.loads((tmp_path / "observed_visits.jsonl").read_text(encoding="utf-8").splitlines()[0])
    validator.validate(first_record)


def test_long_csv_contains_latent_and_observed_records(tmp_path: Path) -> None:
    dataset = build_demo_synthetic_dataset(seed=101)
    export_synthetic_dataset(dataset, tmp_path)

    with (tmp_path / "synthetic_long.csv").open("r", encoding="utf-8", newline="") as handle:
        rows = list(DictReader(handle))

    record_kinds = {row["record_kind"] for row in rows}
    assert record_kinds == {"latent_month", "observed_visit"}
    assert len(rows) == dataset.summary()["latent_month_rows"] + dataset.summary()["observed_visit_rows"]


def test_observed_visit_schema_contract_has_expected_enums() -> None:
    schema = synthetic_observed_visit_schema()

    assert schema["properties"]["eye"]["enum"] == ["OD", "OS"]
    assert schema["properties"]["regime"]["enum"] == ["A", "B", "C", "D"]
    assert schema["properties"]["observation_bundle"]["properties"]["ortho_k_policy"]["properties"]["phase"]["enum"] == [
        "no_ortho_k",
        "on_treatment",
        "early_washout",
        "unresolved_washout",
        "stabilized_off_treatment",
    ]


def test_custom_config_builds_medium_cohort_and_preserves_validation() -> None:
    config = benchmark_dataset_config(seed=303)
    dataset = build_synthetic_dataset(config)

    assert len(dataset.patients) == config.cohort_size
    assert dataset.validation_report.passed is True
    assert sum(dataset.summary()["regime_counts"].values()) == config.cohort_size
