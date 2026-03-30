from __future__ import annotations

from csv import DictWriter
import json
from pathlib import Path
from typing import Any

from myopia_twin.synthetic.cohort_builder import (
    SyntheticDataset,
    build_benchmark_synthetic_dataset,
    build_default_synthetic_dataset_suite,
    build_demo_synthetic_dataset,
)


def _normalize_cell(value: object) -> object:
    if isinstance(value, (dict, list, tuple)):
        return json.dumps(value, ensure_ascii=True, sort_keys=True)
    return value


def _write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    fieldnames: list[str] = []
    for row in rows:
        for key in row:
            if key not in fieldnames:
                fieldnames.append(key)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow({key: _normalize_cell(value) for key, value in row.items()})


def _write_jsonl(path: Path, records: list[dict[str, object]]) -> None:
    with path.open("w", encoding="utf-8") as handle:
        for record in records:
            handle.write(json.dumps(record, ensure_ascii=False, sort_keys=True) + "\n")


def _write_json(path: Path, payload: dict[str, object]) -> None:
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")


def _write_parquet(path: Path, rows: list[dict[str, object]]) -> None:
    try:
        import pyarrow as pa
        import pyarrow.parquet as pq
    except ImportError as exc:
        raise RuntimeError(
            "parquet export requires pyarrow in the current environment"
        ) from exc
    normalized_rows = [{key: _normalize_cell(value) for key, value in row.items()} for row in rows]
    table = pa.Table.from_pylist(normalized_rows)
    pq.write_table(table, path)


def synthetic_observed_visit_schema() -> dict[str, object]:
    return {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "title": "Synthetic observed visit record",
        "type": "object",
        "required": [
            "patient_id",
            "pseudonym",
            "eye",
            "regime",
            "scenario_name",
            "visit_spec",
            "observation_bundle",
            "field_provenance",
        ],
        "properties": {
            "patient_id": {"type": "string"},
            "pseudonym": {"type": "string"},
            "sex": {"enum": ["female", "male"]},
            "eye": {"enum": ["OD", "OS"]},
            "regime": {"enum": ["A", "B", "C", "D"]},
            "scenario_name": {"type": "string"},
            "age_years": {"type": ["number", "null"]},
            "baseline_age_years": {"type": ["number", "null"]},
            "native_keratometry_D": {"type": ["number", "null"]},
            "latent_spherical_equivalent_D": {"type": ["number", "null"]},
            "visit_spec": {
                "type": "object",
                "required": [
                    "visit_index",
                    "month_index",
                    "regime",
                    "axial_length_observed",
                    "spherical_equivalent_observed",
                    "keratometry_observed",
                    "treatment_recorded",
                ],
                "properties": {
                    "visit_index": {"type": "integer"},
                    "month_index": {"type": "integer"},
                    "regime": {"enum": ["A", "B", "C", "D"]},
                    "axial_length_observed": {"type": "boolean"},
                    "spherical_equivalent_observed": {"type": "boolean"},
                    "keratometry_observed": {"type": "boolean"},
                    "treatment_recorded": {"type": "boolean"},
                },
                "additionalProperties": True,
            },
            "observation_bundle": {
                "type": "object",
                "required": [
                    "observation_provenance",
                    "observation_result",
                    "ortho_k_policy",
                    "provenance_plan",
                    "field_provenance",
                ],
                "properties": {
                    "environment_context": {"type": "object"},
                    "field_provenance": {"type": "object"},
                    "measured_keratometry_input_D": {"type": ["number", "null"]},
                    "observation_provenance": {"type": "object"},
                    "observation_result": {
                        "type": "object",
                        "required": ["contract_version", "overall_support_status", "channels"],
                        "properties": {
                            "contract_version": {"const": "observation-operator-v1"},
                            "overall_support_status": {
                                "enum": ["supported", "low_confidence", "blocked"]
                            },
                            "channels": {"type": "object"},
                            "provenance": {"type": "object"},
                            "reason_codes": {"type": "array", "items": {"type": "string"}},
                        },
                        "additionalProperties": True,
                    },
                    "ortho_k_policy": {
                        "type": "object",
                        "required": ["phase", "policy_version", "flags", "reason_codes"],
                        "properties": {
                            "phase": {
                                "enum": [
                                    "no_ortho_k",
                                    "on_treatment",
                                    "early_washout",
                                    "unresolved_washout",
                                    "stabilized_off_treatment",
                                ]
                            },
                            "policy_version": {"type": "string"},
                            "flags": {"type": "array", "items": {"type": "string"}},
                            "reason_codes": {"type": "array", "items": {"type": "string"}},
                        },
                        "additionalProperties": True,
                    },
                    "provenance_plan": {
                        "type": "object",
                        "required": ["patient_id", "device_case", "operator_code"],
                        "properties": {
                            "patient_id": {"type": "string"},
                            "device_case": {
                                "enum": ["same_device", "mixed_harmonized", "mixed_unharmonized"]
                            },
                            "operator_code": {"type": "string"},
                        },
                        "additionalProperties": True,
                    },
                },
                "additionalProperties": True,
            },
            "field_provenance": {"type": "object"},
            "observed_channels": {"type": "object"},
            "latent_state": {"type": "object"},
            "treatment_month": {"type": "object"},
            "oct_sidecar": {"type": "object"},
        },
        "additionalProperties": True,
    }


def render_data_card_markdown(dataset: SyntheticDataset) -> str:
    summary = dataset.summary()
    regime_counts = summary["regime_counts"]
    scenario_counts = summary["scenario_counts"]
    support_counts = summary["support_counts"]
    validation = dataset.validation_report
    return "\n".join(
        (
            "# Synthetic Dataset Data Card",
            "",
            "## Boundary",
            "",
            "Este dataset es sintético, versionado y auditado para QA, demos, Paper 2 y desarrollo del fitter.",
            "No sustituye validación clínica, no representa evidencia real y no soporta claims de accuracy clínica.",
            "",
            "## Config",
            "",
            f"- profile: `{dataset.profile_name}`",
            f"- seed: `{dataset.config.seed}`",
            f"- cohort_size: `{dataset.config.cohort_size}`",
            f"- total_months: `{dataset.config.total_months}`",
            f"- beta_C library: `{dataset.config.beta_c_library_key}`",
            "",
            "## Coverage",
            "",
            f"- regime_counts: `{json.dumps(regime_counts, sort_keys=True)}`",
            f"- scenario_counts: `{json.dumps(scenario_counts, sort_keys=True)}`",
            f"- support_counts: `{json.dumps(support_counts, sort_keys=True)}`",
            f"- latent_month_rows: `{summary['latent_month_rows']}`",
            f"- observed_visit_rows: `{summary['observed_visit_rows']}`",
            "",
            "## Canonical Constraints",
            "",
            "- Core canónico `[L, C, N]` con paso mensual.",
            "- Sin ruido de proceso libre.",
            "- AL es endpoint estructural primario; SER es salida clínica secundaria.",
            "- Ortho-k mantiene canal óptico directo `beta_N` y contaminación observacional explícita.",
            "- `u_ENV` se trata como exposición/contexto, no como terapia equivalente.",
            "",
            "## Provenance",
            "",
            "- Cada grupo de campos lleva `field_provenance` con clases `evidence_backed`, `design_choice` o `synthetic_assumption`.",
            "- Las observaciones pasan por `ObservationOperator` con metadata de dispositivo, software, operador, cycloplegia y washout ortho-k.",
            "",
            "## Validation",
            "",
            f"- passed: `{validation.passed}`",
            f"- checks: `{json.dumps(validation.checks_passed, sort_keys=True)}`",
            f"- issue_count: `{len(validation.issues)}`",
            "",
            "## Non-Claims",
            "",
            "- No usar este dataset como evidencia clínica real.",
            "- No interpretar escenarios de cessation/rebound como causalidad demostrada.",
            "- No reportar performance clínica del sintético como si fuera validación externa.",
            "",
        )
    ) + "\n"


def export_synthetic_dataset(
    dataset: SyntheticDataset,
    output_dir: str | Path,
) -> dict[str, str]:
    target = Path(output_dir)
    target.mkdir(parents=True, exist_ok=True)

    latent_rows = dataset.latent_month_rows()
    observed_rows = dataset.observed_visit_rows()
    long_rows = dataset.long_rows()
    observed_json_records = dataset.observed_visit_json_records()

    observed_parquet = target / "observed_visits.parquet"
    latent_parquet = target / "latent_months.parquet"
    long_csv = target / "synthetic_long.csv"
    visits_jsonl = target / "observed_visits.jsonl"
    schema_json = target / "synthetic_observed_visit.schema.json"
    summary_json = target / "synthetic_dataset_summary.json"
    data_card_md = target / "DATA_CARD.md"

    _write_parquet(observed_parquet, observed_rows)
    _write_parquet(latent_parquet, latent_rows)
    _write_csv(long_csv, long_rows)
    _write_jsonl(visits_jsonl, observed_json_records)
    _write_json(schema_json, synthetic_observed_visit_schema())
    _write_json(summary_json, dataset.summary())
    data_card_md.write_text(render_data_card_markdown(dataset), encoding="utf-8")

    return {
        "observed_parquet": str(observed_parquet),
        "latent_parquet": str(latent_parquet),
        "long_csv": str(long_csv),
        "visits_jsonl": str(visits_jsonl),
        "schema_json": str(schema_json),
        "summary_json": str(summary_json),
        "data_card_md": str(data_card_md),
    }


def export_default_synthetic_datasets(output_root: str | Path) -> dict[str, dict[str, str]]:
    target = Path(output_root)
    target.mkdir(parents=True, exist_ok=True)
    return {
        profile_name: export_synthetic_dataset(dataset, target / profile_name)
        for profile_name, dataset in build_default_synthetic_dataset_suite().items()
    }


__all__ = [
    "build_benchmark_synthetic_dataset",
    "build_default_synthetic_dataset_suite",
    "build_demo_synthetic_dataset",
    "export_default_synthetic_datasets",
    "export_synthetic_dataset",
    "render_data_card_markdown",
    "synthetic_observed_visit_schema",
]
