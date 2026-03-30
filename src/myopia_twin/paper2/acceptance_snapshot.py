from __future__ import annotations

from dataclasses import dataclass
import json
from pathlib import Path
from typing import Any, Literal

from myopia_twin.paper2.artifact_contracts import (
    AcceptanceArtifactBundle,
    ArtifactContractResult,
    BundleContractResult,
    validate_acceptance_snapshot_artifacts,
)

SnapshotStatus = Literal[
    "blocked_threshold_missing",
    "blocked_no_evaluable_cell",
    "blocked_profile_audit_missing",
    "blocked_bootstrap_missing",
    "blocked_not_supported_by_design",
    "blocked_pending_governance",
    "candidate_only_pending_governance",
]
EvidenceState = Literal[
    "missing_artifact",
    "not_run",
    "insufficient_evidence",
    "blocked",
    "empty",
    "evaluable",
]

_ANALYSIS_PLAN_VERSION = "docs/research/PAPER2_PILOT_ANALYSIS_PLAN_v1.md"
_UNLOCK_MATRIX_VERSION = "docs/research/PAPER2_THRESHOLD_UNLOCK_MATRIX_v1.csv"
_DEVICE_STRATA = ("same_device", "harmonized_device", "mixed_unharmonized")
_METRIC_ORDER = (
    "parameter_recovery_error",
    "AL_forecast_MAE_mm",
    "SE_forecast_MAE_D",
    "ranking_stability",
    "low_confidence_rate",
)
_TRACKS = {
    "parameter_recovery_error": ("primary_D", "sensitivity_only"),
    "AL_forecast_MAE_mm": ("scientific",),
    "SE_forecast_MAE_D": ("scientific",),
    "ranking_stability": ("primary_D", "sensitivity_only"),
    "low_confidence_rate": ("operational", "scientific"),
}
_CONFIG_KEYS = {
    "parameter_recovery_error": "parameter_recovery_error",
    "AL_forecast_MAE_mm": "al_forecast_mae_mm",
    "SE_forecast_MAE_D": "se_forecast_mae_D",
    "ranking_stability": "ranking_stability",
    "low_confidence_rate": "low_confidence_rate",
}


def _load_json_if_exists(path: str | Path) -> dict[str, Any] | None:
    target = Path(path)
    if not target.exists():
        return None
    return json.loads(target.read_text(encoding="utf-8"))


def _int_value(row: dict[str, str], key: str) -> int:
    value = row.get(key)
    if value in (None, ""):
        return 0
    return int(value)


def _float_value(row: dict[str, str], key: str) -> float | None:
    value = row.get(key)
    if value in (None, ""):
        return None
    return float(value)


@dataclass(frozen=True)
class AcceptanceSnapshotRow:
    freeze_identifier: str
    analysis_plan_version: str
    unlock_matrix_version: str
    metric: str
    regime: str
    horizon_months: int
    track: str
    device_stratum: str
    denominator: int
    status: SnapshotStatus
    evidence_state: EvidenceState
    threshold_value: float | None
    observed_summary: str
    artifact_summary: str
    bootstrap_summary: str
    profile_likelihood_summary: str
    cycloplegia_rule_applied: str
    ortho_k_rule_applied: str

    def to_row(self) -> dict[str, object]:
        return {
            "analysis_plan_version": self.analysis_plan_version,
            "bootstrap_summary": self.bootstrap_summary,
            "cycloplegia_rule_applied": self.cycloplegia_rule_applied,
            "denominator": self.denominator,
            "device_stratum": self.device_stratum,
            "evidence_state": self.evidence_state,
            "freeze_identifier": self.freeze_identifier,
            "horizon_months": self.horizon_months,
            "metric": self.metric,
            "artifact_summary": self.artifact_summary,
            "observed_summary": self.observed_summary,
            "ortho_k_rule_applied": self.ortho_k_rule_applied,
            "profile_likelihood_summary": self.profile_likelihood_summary,
            "regime": self.regime,
            "status": self.status,
            "threshold_value": self.threshold_value,
            "track": self.track,
            "unlock_matrix_version": self.unlock_matrix_version,
        }


@dataclass(frozen=True)
class AcceptanceSnapshot:
    freeze_identifier: str
    analysis_plan_version: str
    unlock_matrix_version: str
    config_path: str
    rows: tuple[AcceptanceSnapshotRow, ...]
    status_counts: dict[str, int]

    def to_json_dict(self) -> dict[str, object]:
        return {
            "analysis_plan_version": self.analysis_plan_version,
            "config_path": self.config_path,
            "contract_version": "paper2-acceptance-snapshot-v1",
            "freeze_identifier": self.freeze_identifier,
            "rows": [item.to_row() for item in self.rows],
            "status_counts": self.status_counts,
            "unlock_matrix_version": self.unlock_matrix_version,
            "warning": "research_use_only_unapproved_pending_governance_not_validated_for_care",
        }


def _freeze_identifier(freeze_manifest: dict[str, Any] | None, freeze_manifest_path: str | Path) -> str:
    if freeze_manifest is None:
        return Path(freeze_manifest_path).resolve().parent.name
    if freeze_manifest.get("freeze_label"):
        return str(freeze_manifest["freeze_label"])
    return Path(freeze_manifest_path).resolve().parent.name


def _threshold_value(config: dict[str, Any], metric: str) -> float | None:
    threshold_spec = config["thresholds"][_CONFIG_KEYS[metric]]
    return threshold_spec.get("max", threshold_spec.get("min"))


def _cycloplegia_rule(metric: str, track: str) -> str:
    if metric in {
        "AL_forecast_MAE_mm",
        "SE_forecast_MAE_D",
        "ranking_stability",
        "parameter_recovery_error",
    } or (metric == "low_confidence_rate" and track == "scientific"):
        return "cycloplegic_canonical_only"
    if metric == "low_confidence_rate" and track == "operational":
        return "all_captured_cases_visible_noncanonical_not_silenced"
    return "canonical_source_cases_only"


def _ortho_k_rule(metric: str, track: str) -> str:
    if metric in {
        "AL_forecast_MAE_mm",
        "SE_forecast_MAE_D",
        "ranking_stability",
        "parameter_recovery_error",
    } or (metric == "low_confidence_rate" and track == "scientific"):
        return "complete_washout_and_contamination_none_required_for_unlock"
    if metric == "low_confidence_rate" and track == "operational":
        return "all_captured_cases_visible_but_not_unlock_eligible_when_blocked"
    return "complete_washout_and_contamination_none_required_in_fit_dependent_source_cases"


def _supported_by_design(metric: str, track: str, device_stratum: str) -> bool:
    del track
    if metric in {"parameter_recovery_error", "ranking_stability"}:
        return True
    if device_stratum == "mixed_unharmonized":
        return False
    return True


def _metric_rows(
    metric: str,
    track: str,
    regime: str,
    horizon_months: int,
    device_stratum: str,
    recovery_rows: list[dict[str, str]],
    ranking_rows: list[dict[str, str]],
    al_rows: list[dict[str, str]],
    se_rows: list[dict[str, str]],
    low_conf_rows: list[dict[str, str]],
) -> list[dict[str, str]]:
    if metric == "parameter_recovery_error":
        source = recovery_rows
    elif metric == "AL_forecast_MAE_mm":
        source = al_rows
    elif metric == "SE_forecast_MAE_D":
        source = se_rows
    elif metric == "ranking_stability":
        source = ranking_rows
    elif metric == "low_confidence_rate":
        source = low_conf_rows
    else:
        return []
    return [
        row
        for row in source
        if row.get("analysis_track") == track
        and row.get("regime") == regime
        and int(row.get("horizon_months", "0")) == horizon_months
        and row.get("device_stratum") == device_stratum
    ]


def _denominator(metric: str, track: str, rows: list[dict[str, str]]) -> int:
    del track
    if metric == "ranking_stability":
        return sum(_int_value(row, "replay_window_count") for row in rows)
    if metric == "low_confidence_rate":
        return sum(_int_value(row, "sample_count") for row in rows)
    return sum(_int_value(row, "sample_count") for row in rows)


def _observed_summary(metric: str, rows: list[dict[str, str]]) -> str:
    if metric == "ranking_stability":
        relevant = [row for row in rows if _int_value(row, "replay_window_count") > 0]
    else:
        relevant = [row for row in rows if _int_value(row, "sample_count") > 0]
    if not relevant:
        return "no_evaluable_cell"
    parts: list[str] = []
    for row in relevant:
        if metric == "low_confidence_rate":
            parts.append(
                f"n={_int_value(row, 'sample_count')} rate={row.get('low_confidence_rate') or 'NA'}"
            )
        elif metric == "parameter_recovery_error":
            parts.append(
                "n="
                f"{_int_value(row, 'sample_count')} evaluable={_int_value(row, 'evaluable_count')} "
                f"blocked={_int_value(row, 'blocked_count')} "
                f"recovery={row.get('mean_parameter_recovery_error') or 'NA'}"
            )
        elif metric == "ranking_stability":
            parts.append(
                "windows="
                f"{_int_value(row, 'replay_window_count')} evaluable={_int_value(row, 'evaluable_window_count')} "
                f"robust={_int_value(row, 'robust_evaluable_window_count') or _int_value(row, 'evaluable_window_count')} "
                f"gray={_int_value(row, 'robust_gray_zone_window_count')} "
                f"abstain={_int_value(row, 'robust_abstain_window_count')} "
                f"blocked={_int_value(row, 'blocked_window_count')} "
                f"stability={row.get('ranking_stability_mean') or 'NA'}"
            )
        else:
            parts.append(
                f"n={_int_value(row, 'sample_count')} mae={row.get('mean_absolute_error') or 'NA'}"
            )
    return " | ".join(parts)


def _bootstrap_summary(metric: str, rows: list[dict[str, str]]) -> str:
    if metric in {"parameter_recovery_error", "ranking_stability"}:
        return "not_required_for_current_governance_wiring"
    relevant = [row for row in rows if _int_value(row, "sample_count") > 0]
    if not relevant:
        return "bootstrap_not_applicable_without_evaluable_denominator"
    parts: list[str] = []
    for row in relevant:
        if metric == "low_confidence_rate":
            parts.append(
                f"mean={row.get('bootstrap_mean_rate') or 'NA'} range=[{row.get('bootstrap_min_rate') or 'NA'},{row.get('bootstrap_max_rate') or 'NA'}]"
            )
        else:
            parts.append(
                f"mean={row.get('bootstrap_mean_absolute_error') or 'NA'} range=[{row.get('bootstrap_min_absolute_error') or 'NA'},{row.get('bootstrap_max_absolute_error') or 'NA'}]"
            )
    return " | ".join(parts)


def _bootstrap_present(metric: str, rows: list[dict[str, str]], bootstrap_manifest: ArtifactContractResult) -> bool:
    if metric in {"parameter_recovery_error", "ranking_stability"}:
        return True
    if not bootstrap_manifest.valid:
        return False
    relevant = [row for row in rows if _int_value(row, "sample_count") > 0]
    if not relevant:
        return True
    if metric == "low_confidence_rate":
        return all(row.get("bootstrap_mean_rate") not in (None, "") for row in relevant)
    return all(row.get("bootstrap_mean_absolute_error") not in (None, "") for row in relevant)


def _profile_matches(
    metric: str,
    track: str,
    regime: str,
    horizon_months: int,
    device_stratum: str,
    identifiability_rows: list[dict[str, str]],
) -> list[dict[str, str]]:
    matches = [
        row
        for row in identifiability_rows
        if row.get("regime") == regime
        and row.get("device_stratum") == device_stratum
    ]
    if metric == "AL_forecast_MAE_mm":
        return [
            row
            for row in matches
            if row.get("analysis_object") == "prediction_profile"
            and int(row.get("horizon_months", "0")) == horizon_months
        ]
    if metric == "SE_forecast_MAE_D":
        return [row for row in matches if row.get("analysis_object") == "parameter_profile"]
    if metric == "low_confidence_rate" and track == "scientific":
        return matches
    return []


def _profile_summary(matches: list[dict[str, str]]) -> str:
    if not matches:
        return "profile_audit_missing"
    parts = [
        f"{row.get('analysis_object')}:{row.get('name')}={row.get('classification')}"
        for row in matches
    ]
    return " | ".join(parts)


def _profile_required(metric: str, track: str) -> bool:
    if metric in {"AL_forecast_MAE_mm", "SE_forecast_MAE_D"}:
        return True
    return metric == "low_confidence_rate" and track == "scientific"


def _is_candidate_track(metric: str, track: str) -> bool:
    del track
    if metric in {"AL_forecast_MAE_mm", "SE_forecast_MAE_D", "parameter_recovery_error", "ranking_stability"}:
        return True
    return metric == "low_confidence_rate"


def _matching_case_rows(
    rows: list[dict[str, str]],
    *,
    track: str,
    regime: str,
    horizon_months: int,
    device_stratum: str,
) -> list[dict[str, str]]:
    return [
        row
        for row in rows
        if row.get("analysis_track") == track
        and row.get("regime") == regime
        and int(row.get("horizon_months", "0")) == horizon_months
        and row.get("device_stratum") == device_stratum
    ]


@dataclass(frozen=True)
class MetricEvidence:
    evidence_state: EvidenceState
    artifact_summary: str


def _bundle_summary(bundle: BundleContractResult) -> str:
    return bundle.summary_fragment()


def _standard_metric_evidence(
    *,
    metric: str,
    metric_rows: list[dict[str, str]],
    artifact: ArtifactContractResult,
    bundle: BundleContractResult,
) -> MetricEvidence:
    summary = f"{artifact.summary_fragment()} | {_bundle_summary(bundle)}"
    if artifact.validation_state == "missing_artifact":
        return MetricEvidence("missing_artifact", summary)
    if not bundle.valid:
        return MetricEvidence("insufficient_evidence", summary)
    if artifact.validation_state == "not_run":
        return MetricEvidence("not_run", summary)
    if artifact.validation_state == "insufficient_evidence":
        return MetricEvidence("insufficient_evidence", summary)
    if metric == "low_confidence_rate":
        if not metric_rows:
            return MetricEvidence("empty", summary)
        denominator = sum(_int_value(row, "sample_count") for row in metric_rows)
        if denominator == 0:
            return MetricEvidence("empty", summary)
        return MetricEvidence("evaluable", summary)
    if not metric_rows:
        return MetricEvidence("empty", summary)
    denominator = sum(_int_value(row, "sample_count") for row in metric_rows)
    if denominator == 0:
        return MetricEvidence("empty", summary)
    return MetricEvidence("evaluable", summary)


def _ranking_evidence(
    *,
    track: str,
    regime: str,
    horizon_months: int,
    device_stratum: str,
    bundle: BundleContractResult,
    ranking_table: ArtifactContractResult,
    ranking_block_reasons: ArtifactContractResult,
    treatment_provenance_manifest: ArtifactContractResult,
) -> MetricEvidence:
    dependencies = (ranking_table, ranking_block_reasons, treatment_provenance_manifest)
    summary = " | ".join(item.summary_fragment() for item in dependencies + (bundle,))
    if any(item.validation_state == "missing_artifact" for item in dependencies):
        return MetricEvidence("missing_artifact", summary)
    if not bundle.valid:
        return MetricEvidence("insufficient_evidence", summary)
    if all(item.validation_state == "not_run" for item in dependencies[:2]):
        return MetricEvidence("not_run", summary)
    if any(item.validation_state in {"insufficient_evidence", "not_run"} for item in dependencies):
        return MetricEvidence("insufficient_evidence", summary)

    ranking_rows = list(ranking_table.rows)
    ranking_block_rows = list(ranking_block_reasons.rows)
    matching_summary_rows = [
        row
        for row in ranking_rows
        if row.get("analysis_track") == track
        and row.get("regime") == regime
        and int(row.get("horizon_months", "0")) == horizon_months
        and row.get("device_stratum") == device_stratum
    ]
    matching_case_rows = _matching_case_rows(
        ranking_block_rows,
        track=track,
        regime=regime,
        horizon_months=horizon_months,
        device_stratum=device_stratum,
    )
    if not matching_summary_rows and not matching_case_rows:
        return MetricEvidence("empty", summary)
    if len(matching_summary_rows) != 1:
        return MetricEvidence("insufficient_evidence", f"{summary} | ranking_stability:ambiguous_or_missing_summary_row")

    row = matching_summary_rows[0]
    denominator = _int_value(row, "replay_window_count")
    evaluable_count = _int_value(row, "evaluable_window_count")
    robust_evaluable_count = _int_value(row, "robust_evaluable_window_count") or evaluable_count
    robust_gray_zone_count = _int_value(row, "robust_gray_zone_window_count")
    robust_abstain_count = _int_value(row, "robust_abstain_window_count")
    blocked_count = _int_value(row, "blocked_window_count")
    empty_flag = str(row.get("empty_stratum")).lower() == "true"
    if denominator == 0 or empty_flag:
        return MetricEvidence("empty", summary)
    if not matching_case_rows:
        return MetricEvidence("insufficient_evidence", f"{summary} | ranking_stability:no_matching_case_rows")
    if robust_evaluable_count > 0:
        return MetricEvidence("evaluable", summary)
    if robust_gray_zone_count > 0 or robust_abstain_count > 0 or blocked_count > 0:
        return MetricEvidence("blocked", summary)
    return MetricEvidence("insufficient_evidence", f"{summary} | ranking_stability:row_counts_do_not_support_interpretation")


def _parameter_recovery_evidence(
    *,
    track: str,
    regime: str,
    horizon_months: int,
    device_stratum: str,
    bundle: BundleContractResult,
    parameter_recovery_error: ArtifactContractResult,
    synthetic_recovery_results: ArtifactContractResult,
    recovery_block_reasons: ArtifactContractResult,
    replay_design_manifest: ArtifactContractResult,
    synthetic_truth_manifest: ArtifactContractResult,
) -> MetricEvidence:
    dependencies = (
        parameter_recovery_error,
        synthetic_recovery_results,
        recovery_block_reasons,
        replay_design_manifest,
        synthetic_truth_manifest,
    )
    summary = " | ".join(item.summary_fragment() for item in dependencies + (bundle,))
    if any(item.validation_state == "missing_artifact" for item in dependencies):
        return MetricEvidence("missing_artifact", summary)
    if not bundle.valid:
        return MetricEvidence("insufficient_evidence", summary)
    if all(item.validation_state == "not_run" for item in dependencies[:3]):
        return MetricEvidence("not_run", summary)
    if any(item.validation_state in {"insufficient_evidence", "not_run"} for item in dependencies):
        return MetricEvidence("insufficient_evidence", summary)

    recovery_rows = list(parameter_recovery_error.rows)
    synthetic_recovery_result_rows = list(synthetic_recovery_results.rows)
    matching_summary_rows = [
        row
        for row in recovery_rows
        if row.get("analysis_track") == track
        and row.get("regime") == regime
        and int(row.get("horizon_months", "0")) == horizon_months
        and row.get("device_stratum") == device_stratum
    ]
    matching_case_rows = _matching_case_rows(
        synthetic_recovery_result_rows,
        track=track,
        regime=regime,
        horizon_months=horizon_months,
        device_stratum=device_stratum,
    )
    if not matching_summary_rows and not matching_case_rows:
        return MetricEvidence("empty", summary)
    if len(matching_summary_rows) != 1:
        return MetricEvidence("insufficient_evidence", f"{summary} | parameter_recovery_error:ambiguous_or_missing_summary_row")

    row = matching_summary_rows[0]
    denominator = _int_value(row, "sample_count")
    evaluable_count = _int_value(row, "evaluable_count")
    blocked_count = _int_value(row, "blocked_count")
    empty_flag = str(row.get("empty_stratum")).lower() == "true"
    if denominator == 0 or empty_flag:
        return MetricEvidence("empty", summary)
    if not matching_case_rows:
        return MetricEvidence("insufficient_evidence", f"{summary} | parameter_recovery_error:no_matching_case_rows")
    if evaluable_count > 0:
        return MetricEvidence("evaluable", summary)
    if blocked_count > 0:
        return MetricEvidence("blocked", summary)
    return MetricEvidence("insufficient_evidence", f"{summary} | parameter_recovery_error:row_counts_do_not_support_interpretation")


def _evidence_state(
    *,
    metric: str,
    track: str,
    regime: str,
    horizon_months: int,
    device_stratum: str,
    metric_rows: list[dict[str, str]],
    artifacts: AcceptanceArtifactBundle,
) -> MetricEvidence:
    if metric == "ranking_stability":
        return _ranking_evidence(
            track=track,
            regime=regime,
            horizon_months=horizon_months,
            device_stratum=device_stratum,
            bundle=artifacts.ranking_bundle,
            ranking_table=artifacts.ranking_stability_table,
            ranking_block_reasons=artifacts.ranking_block_reasons,
            treatment_provenance_manifest=artifacts.treatment_provenance_manifest,
        )
    if metric == "parameter_recovery_error":
        return _parameter_recovery_evidence(
            track=track,
            regime=regime,
            horizon_months=horizon_months,
            device_stratum=device_stratum,
            bundle=artifacts.synthetic_recovery_bundle,
            parameter_recovery_error=artifacts.parameter_recovery_error,
            synthetic_recovery_results=artifacts.synthetic_recovery_results,
            recovery_block_reasons=artifacts.recovery_block_reasons,
            replay_design_manifest=artifacts.replay_design_manifest,
            synthetic_truth_manifest=artifacts.synthetic_truth_manifest,
        )
    if metric == "AL_forecast_MAE_mm":
        return _standard_metric_evidence(
            metric=metric,
            metric_rows=metric_rows,
            artifact=artifacts.al_forecast_metrics,
            bundle=artifacts.analysis_bundle,
        )
    if metric == "SE_forecast_MAE_D":
        return _standard_metric_evidence(
            metric=metric,
            metric_rows=metric_rows,
            artifact=artifacts.se_forecast_metrics,
            bundle=artifacts.analysis_bundle,
        )
    return _standard_metric_evidence(
        metric=metric,
        metric_rows=metric_rows,
        artifact=artifacts.low_confidence_summary,
        bundle=artifacts.analysis_bundle,
    )


def _status_from_evidence(
    *,
    metric: str,
    track: str,
    device_stratum: str,
    threshold_value: float | None,
    denominator: int,
    evidence_state: EvidenceState,
    bootstrap_ready: bool,
    profile_required: bool,
    profile_manifest_present: bool,
    profile_matches_present: bool,
) -> SnapshotStatus:
    if not _supported_by_design(metric, track, device_stratum):
        return "blocked_not_supported_by_design"
    if evidence_state in {"missing_artifact", "not_run", "insufficient_evidence", "blocked"}:
        return "blocked_pending_governance"
    if evidence_state == "empty" or denominator == 0:
        return "blocked_no_evaluable_cell"
    if not bootstrap_ready:
        return "blocked_bootstrap_missing"
    if profile_required and not profile_manifest_present:
        return "blocked_profile_audit_missing"
    if profile_required and not profile_matches_present:
        return "blocked_profile_audit_missing"
    if threshold_value is None and _is_candidate_track(metric, track):
        return "candidate_only_pending_governance"
    if threshold_value is None:
        return "blocked_threshold_missing"
    return "blocked_pending_governance"


def build_acceptance_snapshot(
    *,
    freeze_manifest_path: str | Path,
    adjudication_table_path: str | Path,
    analysis_population_table_path: str | Path,
    exclusion_log_path: str | Path,
    bootstrap_settings_manifest_path: str | Path,
    profile_likelihood_settings_manifest_path: str | Path,
    al_forecast_metrics_path: str | Path,
    se_forecast_metrics_path: str | Path,
    low_confidence_summary_path: str | Path,
    identifiability_summary_path: str | Path,
    config_path: str | Path,
    ranking_stability_table_path: str | Path | None = None,
    ranking_block_reasons_path: str | Path | None = None,
    treatment_provenance_manifest_path: str | Path | None = None,
    parameter_recovery_error_path: str | Path | None = None,
    synthetic_recovery_results_path: str | Path | None = None,
    recovery_block_reasons_path: str | Path | None = None,
    replay_design_manifest_path: str | Path | None = None,
    synthetic_truth_manifest_path: str | Path | None = None,
) -> AcceptanceSnapshot:
    del adjudication_table_path
    del analysis_population_table_path
    del exclusion_log_path

    config = _load_json_if_exists(config_path)
    if config is None:
        raise FileNotFoundError(f"missing acceptance config: {config_path}")

    freeze_manifest = _load_json_if_exists(freeze_manifest_path)
    artifacts = validate_acceptance_snapshot_artifacts(
        bootstrap_settings_manifest_path=bootstrap_settings_manifest_path,
        profile_likelihood_settings_manifest_path=profile_likelihood_settings_manifest_path,
        al_forecast_metrics_path=al_forecast_metrics_path,
        se_forecast_metrics_path=se_forecast_metrics_path,
        low_confidence_summary_path=low_confidence_summary_path,
        identifiability_summary_path=identifiability_summary_path,
        ranking_stability_table_path=ranking_stability_table_path,
        ranking_block_reasons_path=ranking_block_reasons_path,
        treatment_provenance_manifest_path=treatment_provenance_manifest_path,
        parameter_recovery_error_path=parameter_recovery_error_path,
        synthetic_recovery_results_path=synthetic_recovery_results_path,
        recovery_block_reasons_path=recovery_block_reasons_path,
        replay_design_manifest_path=replay_design_manifest_path,
        synthetic_truth_manifest_path=synthetic_truth_manifest_path,
    )

    al_rows = list(artifacts.al_forecast_metrics.rows)
    se_rows = list(artifacts.se_forecast_metrics.rows)
    low_conf_rows = list(artifacts.low_confidence_summary.rows)
    identifiability_rows = list(artifacts.identifiability_summary.rows)
    ranking_rows = list(artifacts.ranking_stability_table.rows)
    recovery_rows = list(artifacts.parameter_recovery_error.rows)

    freeze_identifier = _freeze_identifier(freeze_manifest, freeze_manifest_path)
    rows: list[AcceptanceSnapshotRow] = []
    for metric in _METRIC_ORDER:
        for track in _TRACKS[metric]:
            horizons = (0,) if metric == "low_confidence_rate" and track == "operational" else (12, 24, 36)
            for regime in ("A", "B", "C", "D"):
                for horizon_months in horizons:
                    for device_stratum in _DEVICE_STRATA:
                        threshold_value = _threshold_value(config, metric)
                        metric_rows = _metric_rows(
                            metric,
                            track,
                            regime,
                            horizon_months,
                            device_stratum,
                            recovery_rows,
                            ranking_rows,
                            al_rows,
                            se_rows,
                            low_conf_rows,
                        )
                        evidence = _evidence_state(
                            metric=metric,
                            track=track,
                            regime=regime,
                            horizon_months=horizon_months,
                            device_stratum=device_stratum,
                            metric_rows=metric_rows,
                            artifacts=artifacts,
                        )
                        denominator = _denominator(metric, track, metric_rows)
                        observed_summary = _observed_summary(metric, metric_rows)
                        bootstrap_summary = _bootstrap_summary(metric, metric_rows)
                        profile_matches = _profile_matches(
                            metric,
                            track,
                            regime,
                            horizon_months,
                            device_stratum,
                            identifiability_rows,
                        )
                        profile_summary = (
                            "not_required_for_current_governance_wiring"
                            if metric in {"parameter_recovery_error", "ranking_stability"}
                            else _profile_summary(profile_matches)
                        )
                        bootstrap_ready = _bootstrap_present(metric, metric_rows, artifacts.bootstrap_settings_manifest)
                        status = _status_from_evidence(
                            metric=metric,
                            track=track,
                            device_stratum=device_stratum,
                            threshold_value=threshold_value,
                            denominator=denominator,
                            evidence_state=evidence.evidence_state,
                            bootstrap_ready=bootstrap_ready,
                            profile_required=_profile_required(metric, track),
                            profile_manifest_present=artifacts.profile_likelihood_settings_manifest.valid,
                            profile_matches_present=bool(profile_matches),
                        )

                        rows.append(
                            AcceptanceSnapshotRow(
                                freeze_identifier=freeze_identifier,
                                analysis_plan_version=_ANALYSIS_PLAN_VERSION,
                                unlock_matrix_version=_UNLOCK_MATRIX_VERSION,
                                metric=metric,
                                regime=regime,
                                horizon_months=horizon_months,
                                track=track,
                                device_stratum=device_stratum,
                                denominator=denominator,
                                status=status,
                                evidence_state=evidence.evidence_state,
                                threshold_value=threshold_value,
                                observed_summary=observed_summary,
                                artifact_summary=evidence.artifact_summary,
                                bootstrap_summary=bootstrap_summary,
                                profile_likelihood_summary=profile_summary,
                                cycloplegia_rule_applied=_cycloplegia_rule(metric, track),
                                ortho_k_rule_applied=_ortho_k_rule(metric, track),
                            )
                        )

    status_counts: dict[str, int] = {}
    for row in rows:
        status_counts[row.status] = status_counts.get(row.status, 0) + 1

    return AcceptanceSnapshot(
        freeze_identifier=freeze_identifier,
        analysis_plan_version=_ANALYSIS_PLAN_VERSION,
        unlock_matrix_version=_UNLOCK_MATRIX_VERSION,
        config_path=str(Path(config_path)),
        rows=tuple(rows),
        status_counts=dict(sorted(status_counts.items())),
    )
