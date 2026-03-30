from __future__ import annotations

from myopia_twin.paper2.acceptance_snapshot import AcceptanceSnapshot


def build_paper2_threshold_note(snapshot: AcceptanceSnapshot) -> str:
    actionable_rows = [
        row
        for row in snapshot.rows
        if row.denominator > 0 or row.status != "blocked_no_evaluable_cell"
    ]
    lines = [
        "# Paper 2 Threshold Candidate Note",
        "",
        "- research_use_only_unapproved_pending_governance_not_validated_for_care",
        "- no_threshold_is_approved_or_automatically_unlocked_by_this_note",
        f"- freeze_identifier: `{snapshot.freeze_identifier}`",
        f"- analysis_plan_version: `{snapshot.analysis_plan_version}`",
        f"- unlock_matrix_version: `{snapshot.unlock_matrix_version}`",
        f"- config_path: `{snapshot.config_path}`",
        "",
        "## Status Counts",
    ]
    for status, count in snapshot.status_counts.items():
        lines.append(f"- `{status}`: {count}")
    lines.extend(
        [
            "",
            "## Candidate And Blocked Cells",
        ]
    )
    if not actionable_rows:
        lines.append("- no_actionable_rows")
    for row in actionable_rows:
        lines.extend(
            [
                f"### {row.metric} | {row.track} | {row.regime} | {row.horizon_months}m | {row.device_stratum}",
                f"- freeze_identifier: `{row.freeze_identifier}`",
                f"- metric: `{row.metric}`",
                f"- track: `{row.track}`",
                f"- regime/horizon strata: `{row.regime}` / `{row.horizon_months}m`",
                f"- device_stratum: `{row.device_stratum}`",
                f"- denominator_exact: `{row.denominator}`",
                f"- evidence_state: `{row.evidence_state}`",
                f"- cycloplegia_rule_applied: `{row.cycloplegia_rule_applied}`",
                f"- ortho_k_rule_applied: `{row.ortho_k_rule_applied}`",
                f"- artifact_summary: {row.artifact_summary}",
                f"- observed_summary: {row.observed_summary}",
                f"- bootstrap_summary: {row.bootstrap_summary}",
                f"- profile_likelihood_summary: {row.profile_likelihood_summary}",
                f"- explicit_state: `{row.status}`",
                "",
            ]
        )
    return "\n".join(lines).rstrip() + "\n"
