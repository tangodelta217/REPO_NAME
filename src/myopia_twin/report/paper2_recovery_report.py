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


def build_paper2_recovery_report(
    *,
    cohort_freeze_identifier: str,
    replay_design_manifest: dict[str, object],
    synthetic_truth_manifest: dict[str, object],
    synthetic_recovery_rows: list[dict[str, object]],
    parameter_recovery_rows: list[dict[str, object]],
    recovery_block_rows: list[dict[str, object]],
) -> str:
    retained = [row for row in synthetic_recovery_rows if row["recovery_support_status"] == "evaluable"]
    blocked = [row for row in synthetic_recovery_rows if row["recovery_support_status"] != "evaluable"]
    low_confidence_count = sum(1 for row in retained if str(row["low_confidence_reasons"]))
    identifiability_count = sum(1 for row in retained if str(row["identifiability_warnings"]))

    lines = [
        "# Paper 2 Synthetic Recovery Report",
        "",
        "- research_use_only_not_validated_for_care",
        "- real_fitted_parameters_are_never_used_as_truth",
        "- no_threshold_is_modified_or_approved_by_this_report",
        f"- cohort_freeze_identifier: `{cohort_freeze_identifier}`",
        f"- replay_design_identifier: `{replay_design_manifest['design_identifier']}`",
        "",
        "## Truth Generation Assumptions",
    ]
    for key, value in synthetic_truth_manifest.get("truth_generation_assumptions", {}).items():
        lines.append(f"- `{key}`: `{value}`")

    lines.extend(
        [
            "",
            "## Retained And Blocked Cases",
            f"- retained_evaluable_cases: `{len(retained)}`",
            f"- blocked_cases: `{len(blocked)}`",
            f"- low_confidence_evaluable_cases: `{low_confidence_count}`",
            f"- identifiability_warning_evaluable_cases: `{identifiability_count}`",
        ]
    )
    if recovery_block_rows:
        lines.extend(
            _table(
                ["track", "regime", "horizon", "device", "reason", "count"],
                [
                    (
                        str(track),
                        str(regime),
                        f"{horizon}m",
                        str(device),
                        str(reason),
                        str(count),
                    )
                    for (track, regime, horizon, device, reason), count in sorted(
                        {
                            (
                                row["analysis_track"],
                                row["regime"],
                                row["horizon_months"],
                                row["device_stratum"],
                                row["recovery_block_reason"],
                            ): sum(
                                1
                                for item in recovery_block_rows
                                if item["analysis_track"] == row["analysis_track"]
                                and item["regime"] == row["regime"]
                                and item["horizon_months"] == row["horizon_months"]
                                and item["device_stratum"] == row["device_stratum"]
                                and item["recovery_block_reason"] == row["recovery_block_reason"]
                            )
                            for row in recovery_block_rows
                        }.items()
                    )
                ],
            )
        )
    else:
        lines.append("- no_blocked_cases")

    lines.extend(["", "## Recovery Tables"])
    nonempty = [row for row in parameter_recovery_rows if int(row["sample_count"]) > 0]
    if nonempty:
        lines.extend(
            _table(
                ["track", "regime", "horizon", "device", "n", "evaluable", "blocked", "mean", "range"],
                [
                    (
                        str(row["analysis_track"]),
                        str(row["regime"]),
                        f"{row['horizon_months']}m",
                        str(row["device_stratum"]),
                        str(row["sample_count"]),
                        str(row["evaluable_count"]),
                        str(row["blocked_count"]),
                        str(row["mean_parameter_recovery_error"]),
                        (
                            "NA"
                            if row["min_parameter_recovery_error"] is None or row["max_parameter_recovery_error"] is None
                            else f"[{row['min_parameter_recovery_error']},{row['max_parameter_recovery_error']}]"
                        ),
                    )
                    for row in nonempty[:36]
                ],
            )
        )
    else:
        lines.append("- no_recovery_rows")

    lines.extend(
        [
            "",
            "## Identifiability Caveats",
            "- recovery errors remain model-conditioned and must be interpreted alongside low-confidence and identifiability warnings.",
            "- same_device and harmonized_device remain separated throughout.",
            "- primary_D and sensitivity_only remain separated throughout.",
            "- mixed_unharmonized cells remain blocked or empty; they are never treated as fit-dependent evaluable evidence.",
            "",
            "## Limitations",
            "- blocked or empty cells remain explicit and are never converted into zero or pass.",
            "- this pipeline does not compare against a threshold and does not approve Paper 2.",
            "- synthetic replay preserves observational gating patterns as metadata/design constraints; it does not introduce a new noncanonical measurement model.",
        ]
    )
    return "\n".join(lines).rstrip() + "\n"
