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


def build_paper2_ranking_report(
    *,
    cohort_freeze_identifier: str,
    cohort_freeze_manifest: dict[str, object],
    cluster_manifest_rows: list[dict[str, str]],
    treatment_provenance_manifest: dict[str, object],
    replay_window_rows: list[dict[str, object]],
    ranking_table_rows: list[dict[str, object]],
    ranking_block_reason_rows: list[dict[str, object]],
    min_replay_windows: int,
) -> str:
    site_clusters = sorted(
        {
            row["cluster_id"]
            for row in cluster_manifest_rows
            if row.get("cluster_axis") == "site_id" and row.get("cluster_id")
        }
    )
    point_evaluable_cases = [row for row in ranking_block_reason_rows if row["ranking_case_status"] == "evaluable"]
    blocked_cases = [row for row in ranking_block_reason_rows if row["ranking_case_status"] != "evaluable"]
    robust_evaluable_cases = [
        row for row in ranking_block_reason_rows if row.get("robust_interpretability_status") == "evaluable"
    ]
    gray_zone_cases = [row for row in ranking_block_reason_rows if row.get("robust_interpretability_status") == "gray_zone"]
    abstain_cases = [row for row in ranking_block_reason_rows if row.get("robust_interpretability_status") == "abstain"]
    confounding_count = sum(1 for row in ranking_block_reason_rows if str(row["confounding_sensitive"]).lower() == "true")
    prior_dominated_count = sum(
        1 for row in ranking_block_reason_rows if str(row["prior_dominated_signal"]).lower() == "true"
    )
    insufficiency_rows = [
        row
        for row in ranking_table_rows
        if int(row["replay_window_count"]) > 0 and int(row["evaluable_window_count"]) < min_replay_windows
    ]

    lines = [
        "# Paper 2 Ranking Evidence Report",
        "",
        "- research_use_only_model_conditioned_not_validated_for_care",
        "- ranking_stability_is_not_observed_clinical_efficacy",
        "- no_threshold_is_approved_or_modified_by_this_report",
        f"- cohort_freeze_identifier: `{cohort_freeze_identifier}`",
        f"- freeze_scope: `{cohort_freeze_manifest.get('freeze_scope') or cohort_freeze_manifest.get('freeze_label') or cohort_freeze_identifier}`",
        f"- site_cluster_count: `{len(site_clusters)}`",
        f"- min_replay_windows: `{min_replay_windows}`",
        "",
        "## Transportability Context",
        f"- site_clusters_visible: `{';'.join(site_clusters) if site_clusters else 'none'}`",
        f"- cohort_patient_count: `{cohort_freeze_manifest.get('counts', {}).get('patient_count', 0)}`",
        f"- cohort_bundle_count: `{cohort_freeze_manifest.get('counts', {}).get('bundle_count', 0)}`",
        "- this pipeline does not run model updating, recalibration, or causal validation.",
        "",
        "## Replay Eligibility",
        f"- provenance_complete_eye_series_count: `{treatment_provenance_manifest.get('counts', {}).get('provenance_complete_eye_series_count', 0)}`",
        f"- replay_windows_total: `{len(replay_window_rows)}`",
        f"- point_ranking_cases_computed: `{len(point_evaluable_cases)}`",
        f"- robust_interpretability_evaluable: `{len(robust_evaluable_cases)}`",
        f"- robust_interpretability_gray_zone: `{len(gray_zone_cases)}`",
        f"- robust_interpretability_abstain: `{len(abstain_cases)}`",
        f"- replay_windows_blocked_before_point_metric: `{len(blocked_cases)}`",
    ]
    if replay_window_rows:
        lines.extend(
            _table(
                ["window_id", "regime", "horizon", "track", "device", "eligibility", "robust", "strategy", "reasons"],
                [
                    (
                        str(row["replay_window_id"]),
                        str(row["regime"]),
                        f"{row['horizon_months']}m",
                        str(row["analysis_track"]),
                        str(row["device_stratum"]),
                        str(row["replay_eligibility_status"]),
                        str(row.get("robust_interpretability_status") or "not_run"),
                        str(row["observed_treatment_strategy"]),
                        str(row["reason_codes"] or "-"),
                    )
                    for row in replay_window_rows[:24]
                ],
            )
        )
    else:
        lines.append("- no_replay_windows")

    lines.extend(["", "## Ranking Tables"])
    nonempty_table_rows = [row for row in ranking_table_rows if int(row["replay_window_count"]) > 0]
    if nonempty_table_rows:
        lines.extend(
            _table(
                [
                    "track",
                    "regime",
                    "horizon",
                    "device",
                    "windows",
                    "point",
                    "robust",
                    "gray",
                    "abstain",
                    "blocked",
                    "mean",
                    "prior_dominated",
                    "confounding_sensitive",
                    "no_eval_window",
                ],
                [
                    (
                        str(row["analysis_track"]),
                        str(row["regime"]),
                        f"{row['horizon_months']}m",
                        str(row["device_stratum"]),
                        str(row["replay_window_count"]),
                        str(row["evaluable_window_count"]),
                        str(row.get("robust_evaluable_window_count", row["evaluable_window_count"])),
                        str(row.get("robust_gray_zone_window_count", 0)),
                        str(row.get("robust_abstain_window_count", 0)),
                        str(row["blocked_window_count"]),
                        str(row["ranking_stability_mean"]),
                        str(row["prior_dominated_signal_count"]),
                        str(row["confounding_sensitive_count"]),
                        str(row["no_evaluable_counterfactual_window_count"]),
                    )
                    for row in nonempty_table_rows[:36]
                ],
            )
        )
    else:
        lines.append("- no_nonempty_ranking_cells")

    lines.extend(
        [
            "",
            "## Heterogeneity Summary",
            "- ranking cells remain separated by regime, horizon, track, and device_stratum.",
            "- same_device and harmonized_device are never pooled in this report.",
            "- primary_D and sensitivity_only are never collapsed.",
        ]
    )
    if insufficiency_rows:
        lines.append(f"- insufficiency_rows_below_min_replay_windows: `{len(insufficiency_rows)}`")
    else:
        lines.append("- insufficiency_rows_below_min_replay_windows: `0`")

    lines.extend(
        [
            "",
            "## Warnings",
            f"- confounding_sensitive_window_count: `{confounding_count}`",
            f"- prior_dominated_window_count: `{prior_dominated_count}`",
            "- robust_interpretability_status governs whether any point ranking should be read as interpretable evidence.",
            "- unsupported_counterfactual, prior_dominated_signal, gray_zone, abstain, and no_evaluable_counterfactual_window remain explicit and are not converted into zero or pass states.",
            "- replay evidence is model-conditioned consistency evidence only.",
            "",
            "## Limitations",
            "- observed-treatment replay is not a causal identification strategy.",
            "- windows blocked by missing provenance, ortho-k contamination, incomplete washout, or mixed_unharmonized device remain outside fit-dependent interpretation.",
            "- point ranking stability can still be present while robust_interpretability_status is gray_zone or abstain; those rows remain descriptive only.",
            "- this report is unapproved and cannot be used as clinical recommendation automation.",
        ]
    )
    return "\n".join(lines).rstrip() + "\n"
