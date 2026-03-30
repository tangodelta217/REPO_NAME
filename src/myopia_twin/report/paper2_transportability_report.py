from __future__ import annotations

from typing import Sequence


def _table(headers: Sequence[str], rows: Sequence[Sequence[str]]) -> list[str]:
    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join("---" for _ in headers) + " |",
    ]
    for row in rows:
        lines.append("| " + " | ".join(row) + " |")
    return lines


def build_paper2_transportability_report(
    *,
    cohort_freeze_identifier: str,
    validation_split_manifest: dict[str, object],
    fold_rows: list[dict[str, object]],
    temporal_validation_rows: list[dict[str, object]],
    iecv_validation_rows: list[dict[str, object]],
    heterogeneity_summary_rows: list[dict[str, object]],
) -> str:
    insufficiency_flags = validation_split_manifest.get("insufficiency_flags", [])
    lines = [
        "# Paper 2 Transportability Report",
        "",
        "- research_use_only_not_validated_for_care",
        "- no_model_updating_no_recalibration_no_threshold_comparison",
        f"- cohort_freeze_identifier: `{cohort_freeze_identifier}`",
        f"- validation_split_policy: `{validation_split_manifest['split_policy']}`",
        "",
        "## Fold Inventory",
    ]
    if fold_rows:
        lines.extend(
            _table(
                [
                    "fold_id",
                    "split_type",
                    "train_scope",
                    "test_scope",
                    "patient_count_train",
                    "patient_count_test",
                    "evaluable_train",
                    "evaluable_test",
                    "insufficiency_flags",
                ],
                [
                    (
                        str(row["fold_id"]),
                        str(row["split_type"]),
                        str(row["train_scope"]),
                        str(row["test_scope"]),
                        str(row["patient_count_train"]),
                        str(row["patient_count_test"]),
                        str(row["evaluable_eye_series_count_train"]),
                        str(row["evaluable_eye_series_count_test"]),
                        str(row["insufficiency_flags"] or "-"),
                    )
                    for row in fold_rows
                ],
            )
        )
    else:
        lines.append("- no_folds_emitted")

    lines.extend(["", "## Temporal Validation"])
    temporal_nonempty = [row for row in temporal_validation_rows if row["sample_count_test"] or row["insufficiency_flags"]]
    if temporal_nonempty:
        lines.extend(
            _table(
                ["fold_id", "metric", "track", "regime", "horizon", "device", "n_test", "estimate", "ci", "flags"],
                [
                    (
                        str(row["fold_id"]),
                        str(row["metric"]),
                        str(row["analysis_track"]),
                        str(row["regime"]),
                        f"{row['horizon_months']}m",
                        str(row["device_stratum"]),
                        str(row["sample_count_test"]),
                        str(row["estimate"]),
                        (
                            "NA"
                            if row["ci_lower"] is None or row["ci_upper"] is None
                            else f"[{row['ci_lower']},{row['ci_upper']}]"
                        ),
                        str(row["insufficiency_flags"] or "-"),
                    )
                    for row in temporal_nonempty[:24]
                ],
            )
        )
    else:
        lines.append("- no_temporal_rows")

    lines.extend(["", "## IECV Validation"])
    iecv_nonempty = [row for row in iecv_validation_rows if row["sample_count_test"] or row["insufficiency_flags"]]
    if iecv_nonempty:
        lines.extend(
            _table(
                ["fold_id", "metric", "track", "regime", "horizon", "device", "n_test", "estimate", "ci", "flags"],
                [
                    (
                        str(row["fold_id"]),
                        str(row["metric"]),
                        str(row["analysis_track"]),
                        str(row["regime"]),
                        f"{row['horizon_months']}m",
                        str(row["device_stratum"]),
                        str(row["sample_count_test"]),
                        str(row["estimate"]),
                        (
                            "NA"
                            if row["ci_lower"] is None or row["ci_upper"] is None
                            else f"[{row['ci_lower']},{row['ci_upper']}]"
                        ),
                        str(row["insufficiency_flags"] or "-"),
                    )
                    for row in iecv_nonempty[:24]
                ],
            )
        )
    else:
        lines.append("- no_iecv_rows")

    lines.extend(["", "## Heterogeneity Summary"])
    if heterogeneity_summary_rows:
        lines.extend(
            _table(
                ["split_type", "metric", "track", "regime", "horizon", "device", "folds", "evaluable", "range", "flags"],
                [
                    (
                        str(row["split_type"]),
                        str(row["metric"]),
                        str(row["analysis_track"]),
                        str(row["regime"]),
                        f"{row['horizon_months']}m",
                        str(row["device_stratum"]),
                        str(row["fold_count"]),
                        str(row["evaluable_fold_count"]),
                        str(row["heterogeneity_range"]),
                        str(row["insufficiency_flags"] or "-"),
                    )
                    for row in heterogeneity_summary_rows[:36]
                ],
            )
        )
    else:
        lines.append("- no_heterogeneity_rows")

    lines.extend(
        [
            "",
            "## Limitations",
            f"- split_manifest_insufficiency_flags: `{';'.join(insufficiency_flags) if insufficiency_flags else 'none'}`",
            "- empty or insufficient folds are emitted explicitly and are not converted into zero or pass states.",
            "- same_device and harmonized_device remain separated throughout validation outputs.",
            "- primary_D and sensitivity_only are not collapsed; this sprint does not evaluate ranking stability.",
            "- mixed_unharmonized does not enter fit-dependent performance cells.",
            "- this report is compatible with later governance snapshots but does not itself approve thresholds.",
        ]
    )
    return "\n".join(lines).rstrip() + "\n"
