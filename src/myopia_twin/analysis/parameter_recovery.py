from __future__ import annotations

import csv
import json
from pathlib import Path
from statistics import fmean
from typing import Any

from myopia_twin.experiments.identifiability import _normalized_parameter_recovery_error
from myopia_twin.inference.constrained_fit import fit_constrained_eye
from myopia_twin.io.patient_loader import build_constrained_fit_visits, normalize_patient_payload
from myopia_twin.io.patient_schema import load_patient_payload
from myopia_twin.io.regime_classifier import classify_patient_regimes
from myopia_twin.report.fit_report import combined_low_confidence_reasons
from myopia_twin.synthetic.cohort import population_with_beta_c_library

_TRACKS = ("primary_D", "sensitivity_only")
_DEVICE_STRATA = ("same_device", "harmonized_device", "mixed_unharmonized")


def _load_json(path: str | Path) -> dict[str, Any]:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def _load_csv(path: str | Path) -> list[dict[str, str]]:
    with Path(path).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def parameter_recovery_result_fieldnames() -> list[str]:
    return [
        "synthetic_patient_id",
        "template_id",
        "analysis_track",
        "regime",
        "horizon_months",
        "device_stratum",
        "recovery_support_status",
        "recovery_block_reason",
        "parameter_recovery_error",
        "truth_mu0_mm_per_month",
        "truth_q_eff_per_month",
        "truth_response_gain_mm_per_month",
        "estimated_mu0_mm_per_month",
        "estimated_q_eff_per_month",
        "estimated_response_gain_mm_per_month",
        "low_confidence_reasons",
        "identifiability_warnings",
    ]


def parameter_recovery_table_fieldnames() -> list[str]:
    return [
        "metric",
        "analysis_track",
        "regime",
        "horizon_months",
        "device_stratum",
        "sample_count",
        "evaluable_count",
        "blocked_count",
        "mean_parameter_recovery_error",
        "min_parameter_recovery_error",
        "max_parameter_recovery_error",
        "empty_stratum",
    ]


def recovery_block_reason_fieldnames() -> list[str]:
    return [
        "synthetic_patient_id",
        "template_id",
        "analysis_track",
        "regime",
        "horizon_months",
        "device_stratum",
        "recovery_block_reason",
        "source_reason",
    ]


def _bool(value: object) -> bool:
    if isinstance(value, bool):
        return value
    return str(value).lower() == "true"


def _aggregate(case_rows: list[dict[str, object]]) -> tuple[dict[str, object], ...]:
    grouped: dict[tuple[str, str, int, str], list[dict[str, object]]] = {}
    for row in case_rows:
        grouped.setdefault(
            (
                str(row["analysis_track"]),
                str(row["regime"]),
                int(row["horizon_months"]),
                str(row["device_stratum"]),
            ),
            [],
        ).append(row)

    rows: list[dict[str, object]] = []
    for track in _TRACKS:
        for regime in ("A", "B", "C", "D"):
            for horizon_months in (12, 24, 36):
                for device_stratum in _DEVICE_STRATA:
                    items = grouped.get((track, regime, horizon_months, device_stratum), [])
                    evaluable = [
                        float(item["parameter_recovery_error"])
                        for item in items
                        if item["parameter_recovery_error"] not in (None, "")
                    ]
                    rows.append(
                        {
                            "metric": "parameter_recovery_error",
                            "analysis_track": track,
                            "regime": regime,
                            "horizon_months": horizon_months,
                            "device_stratum": device_stratum,
                            "sample_count": len(items),
                            "evaluable_count": len(evaluable),
                            "blocked_count": sum(1 for item in items if item["parameter_recovery_error"] in (None, "")),
                            "mean_parameter_recovery_error": None if not evaluable else round(fmean(evaluable), 6),
                            "min_parameter_recovery_error": None if not evaluable else round(min(evaluable), 6),
                            "max_parameter_recovery_error": None if not evaluable else round(max(evaluable), 6),
                            "empty_stratum": len(items) == 0,
                        }
                    )
    return tuple(rows)


def run_parameter_recovery_analysis(
    *,
    synthetic_output_dir: str | Path,
    beta_c_library_key: str = "class_agnostic_default",
) -> tuple[tuple[dict[str, object], ...], tuple[dict[str, object], ...], tuple[dict[str, object], ...]]:
    root = Path(synthetic_output_dir)
    index_rows = _load_csv(root / "synthetic_patient_index.csv")
    _, population = population_with_beta_c_library(beta_c_library_key)
    box = population_with_beta_c_library(beta_c_library_key)[0].child_parameter_box

    result_rows: list[dict[str, object]] = []
    block_rows: list[dict[str, object]] = []
    for row in index_rows:
        synthetic_patient_id = row["synthetic_patient_id"]
        template_id = row["template_id"]
        truth_payload = _load_json(row["truth_json"])
        truth_params = truth_payload["truth_child_params"]
        base_row = {
            "synthetic_patient_id": synthetic_patient_id,
            "template_id": template_id,
            "analysis_track": row["analysis_track"],
            "regime": row["regime"],
            "horizon_months": int(row["horizon_months"]),
            "device_stratum": row["device_stratum"],
            "truth_mu0_mm_per_month": truth_params["mu0_mm_per_month"],
            "truth_q_eff_per_month": truth_params["q_eff_per_month"],
            "truth_response_gain_mm_per_month": truth_params["response_gain_mm_per_month"],
        }
        if not _bool(row["fit_template_eligible"]):
            blocked = {
                **base_row,
                "recovery_support_status": "blocked",
                "recovery_block_reason": row["template_block_reason"] or "template_not_fit_eligible",
                "parameter_recovery_error": None,
                "estimated_mu0_mm_per_month": None,
                "estimated_q_eff_per_month": None,
                "estimated_response_gain_mm_per_month": None,
                "low_confidence_reasons": "",
                "identifiability_warnings": "",
            }
            result_rows.append(blocked)
            block_rows.append(
                {
                    "synthetic_patient_id": synthetic_patient_id,
                    "template_id": template_id,
                    "analysis_track": row["analysis_track"],
                    "regime": row["regime"],
                    "horizon_months": int(row["horizon_months"]),
                    "device_stratum": row["device_stratum"],
                    "recovery_block_reason": row["template_block_reason"] or "template_not_fit_eligible",
                    "source_reason": "template_design",
                }
            )
            continue

        payload = load_patient_payload(Path(row["patient_longitudinal_json"]))
        record = normalize_patient_payload(payload, source_path=row["patient_longitudinal_json"])
        classification = classify_patient_regimes(record)
        eye = str(payload["visits"][0]["eyes"][0]["eye"])
        eye_classification = next(item for item in classification.eyes if item.eye == eye)
        if not eye_classification.supported_for_individual_fit:
            blocked_reason = eye_classification.unsupported_reason or "fit_not_supported"
            blocked = {
                **base_row,
                "recovery_support_status": "blocked",
                "recovery_block_reason": blocked_reason,
                "parameter_recovery_error": None,
                "estimated_mu0_mm_per_month": None,
                "estimated_q_eff_per_month": None,
                "estimated_response_gain_mm_per_month": None,
                "low_confidence_reasons": ";".join(eye_classification.confidence_flags),
                "identifiability_warnings": "",
            }
            result_rows.append(blocked)
            block_rows.append(
                {
                    "synthetic_patient_id": synthetic_patient_id,
                    "template_id": template_id,
                    "analysis_track": row["analysis_track"],
                    "regime": row["regime"],
                    "horizon_months": int(row["horizon_months"]),
                    "device_stratum": row["device_stratum"],
                    "recovery_block_reason": blocked_reason,
                    "source_reason": "runtime_fit_support",
                }
            )
            continue

        fit_result = fit_constrained_eye(
            regime=eye_classification.regime,
            visits=build_constrained_fit_visits(record, eye),
        )
        from myopia_twin.model.minimal import ChildParams

        truth_child = ChildParams(
            mu0_mm_per_month=float(truth_params["mu0_mm_per_month"]),
            q_eff_per_month=float(truth_params["q_eff_per_month"]),
            response_gain_mm_per_month=float(truth_params["response_gain_mm_per_month"]),
            age0_years=float(truth_params["age0_years"]),
        )
        estimated_child = ChildParams(
            mu0_mm_per_month=fit_result.fitted_params.mu0_mm_per_month,
            q_eff_per_month=fit_result.fitted_params.q_eff_per_month,
            response_gain_mm_per_month=fit_result.fitted_params.response_gain_mm_per_month,
            age0_years=truth_child.age0_years,
        )
        error = _normalized_parameter_recovery_error(truth_child, estimated_child, box)
        result_rows.append(
            {
                **base_row,
                "recovery_support_status": "evaluable",
                "recovery_block_reason": "",
                "parameter_recovery_error": round(error, 6),
                "estimated_mu0_mm_per_month": round(estimated_child.mu0_mm_per_month, 6),
                "estimated_q_eff_per_month": round(estimated_child.q_eff_per_month, 6),
                "estimated_response_gain_mm_per_month": round(estimated_child.response_gain_mm_per_month, 6),
                "low_confidence_reasons": ";".join(combined_low_confidence_reasons(eye_classification, fit_result)),
                "identifiability_warnings": ";".join(fit_result.identifiability_warnings),
            }
        )

    result_rows = sorted(
        result_rows,
        key=lambda item: (
            str(item["analysis_track"]),
            str(item["regime"]),
            int(item["horizon_months"]),
            str(item["device_stratum"]),
            str(item["synthetic_patient_id"]),
        ),
    )
    block_rows = sorted(
        block_rows,
        key=lambda item: (
            str(item["analysis_track"]),
            str(item["regime"]),
            int(item["horizon_months"]),
            str(item["device_stratum"]),
            str(item["synthetic_patient_id"]),
        ),
    )
    table_rows = _aggregate(result_rows)
    return tuple(result_rows), table_rows, tuple(block_rows)
