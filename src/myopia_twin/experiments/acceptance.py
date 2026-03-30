from __future__ import annotations

from dataclasses import asdict, dataclass
import hashlib
import json
from pathlib import Path
from typing import Literal

from myopia_twin.experiments.identifiability import (
    ExperimentCell,
    ExperimentSummary,
    build_paper2_matrix,
    run_identifiability_experiment,
)

MetricName = Literal[
    "parameter_recovery_error",
    "al_forecast_mae_mm",
    "se_forecast_mae_D",
    "ranking_stability",
    "low_confidence_rate",
]
MetricStatus = Literal["pass", "fail", "blocked"]
AggregateStatus = Literal["pass", "fail", "blocked"]

_DEFAULT_CONFIG_PATH = Path(__file__).resolve().parents[3] / "config" / "paper2_acceptance_v1.json"
_FAIL_PRIORITY = {"pass": 0, "blocked": 1, "fail": 2}
_THRESHOLD_DIRECTIONS: dict[MetricName, str] = {
    "parameter_recovery_error": "max",
    "al_forecast_mae_mm": "max",
    "se_forecast_mae_D": "max",
    "ranking_stability": "min",
    "low_confidence_rate": "max",
}


@dataclass(frozen=True)
class ThresholdSpec:
    metric_name: MetricName
    comparator: Literal["min", "max"]
    threshold_value: float | None
    scientific_status: str
    note: str

    def to_json_dict(self) -> dict[str, object]:
        return {
            "comparator": self.comparator,
            "metric_name": self.metric_name,
            "note": self.note,
            "scientific_status": self.scientific_status,
            "threshold_value": self.threshold_value,
        }


@dataclass(frozen=True)
class ManifestEntry:
    index: int
    seed: int
    cell: ExperimentCell
    cell_key: str

    def to_json_dict(self) -> dict[str, object]:
        return {
            "adherence_known": self.cell.adherence_known,
            "cell_key": self.cell_key,
            "index": self.index,
            "observed_visits": self.cell.observed_visits,
            "regime": self.cell.regime,
            "seed": self.seed,
            "treatment_pattern": self.cell.treatment_pattern,
        }


@dataclass(frozen=True)
class Manifest:
    contract_version: str
    config_signature: str
    experiment_config: dict[str, object]
    entries: tuple[ManifestEntry, ...]

    def to_json_dict(self) -> dict[str, object]:
        return {
            "config_signature": self.config_signature,
            "contract_version": self.contract_version,
            "entries": [item.to_json_dict() for item in self.entries],
            "experiment_config": self.experiment_config,
        }


@dataclass(frozen=True)
class MetricEvaluation:
    metric_name: MetricName
    metric_value: float
    comparator: Literal["min", "max"]
    threshold_value: float | None
    status: MetricStatus
    reason: str

    def to_json_dict(self) -> dict[str, object]:
        return {
            "comparator": self.comparator,
            "metric_name": self.metric_name,
            "metric_value": round(self.metric_value, 6),
            "reason": self.reason,
            "status": self.status,
            "threshold_value": self.threshold_value,
        }


@dataclass(frozen=True)
class CellAcceptanceResult:
    manifest_entry: ManifestEntry
    summary: ExperimentSummary
    metric_evaluations: tuple[MetricEvaluation, ...]
    status: AggregateStatus
    reasons: tuple[str, ...]

    def to_json_dict(self) -> dict[str, object]:
        return {
            "cell": self.manifest_entry.to_json_dict(),
            "estimated_parameters": list(self.summary.estimated_parameters),
            "low_confidence_flags": self.summary.low_confidence_flags,
            "metric_evaluations": [item.to_json_dict() for item in self.metric_evaluations],
            "reasons": list(self.reasons),
            "status": self.status,
            "summary": {
                "adherence_known": self.summary.adherence_known,
                "al_forecast_mae_mm": round(self.summary.al_forecast_mae_mm, 6),
                "beta_c_library_key": self.summary.beta_c_library_key,
                "cohort_size": self.summary.cohort_size,
                "low_confidence_rate": round(self.summary.low_confidence_rate, 6),
                "observed_visits": self.summary.observed_visits,
                "parameter_recovery_error": round(self.summary.parameter_recovery_error, 6),
                "ranking_stability": round(self.summary.ranking_stability, 6),
                "regime": self.summary.regime,
                "se_forecast_mae_D": round(self.summary.se_forecast_mae_D, 6),
                "treatment_pattern": self.summary.treatment_pattern,
            },
        }


@dataclass(frozen=True)
class GroupAcceptanceResult:
    group_key: str
    status: AggregateStatus
    total_cells: int
    pass_count: int
    fail_count: int
    blocked_count: int
    reasons: tuple[str, ...]

    def to_json_dict(self) -> dict[str, object]:
        return {
            "blocked_count": self.blocked_count,
            "fail_count": self.fail_count,
            "group_key": self.group_key,
            "pass_count": self.pass_count,
            "reasons": list(self.reasons),
            "status": self.status,
            "total_cells": self.total_cells,
        }


@dataclass(frozen=True)
class AcceptanceReport:
    contract_version: str
    source_doc: str
    threshold_policy: str
    manifest: Manifest
    thresholds: dict[MetricName, ThresholdSpec]
    overall_status: AggregateStatus
    cell_results: tuple[CellAcceptanceResult, ...]
    by_regime: dict[str, GroupAcceptanceResult]
    by_scenario: dict[str, GroupAcceptanceResult]
    blocking_todos: tuple[str, ...]

    def to_json_dict(self) -> dict[str, object]:
        return {
            "blocking_todos": list(self.blocking_todos),
            "by_regime": {key: value.to_json_dict() for key, value in self.by_regime.items()},
            "by_scenario": {key: value.to_json_dict() for key, value in self.by_scenario.items()},
            "cell_results": [item.to_json_dict() for item in self.cell_results],
            "contract_version": self.contract_version,
            "manifest": self.manifest.to_json_dict(),
            "overall_status": self.overall_status,
            "source_doc": self.source_doc,
            "threshold_policy": self.threshold_policy,
            "thresholds": {key: value.to_json_dict() for key, value in self.thresholds.items()},
        }


def _cell_key(cell: ExperimentCell) -> str:
    adherence = "known" if cell.adherence_known else "unknown"
    return f"{cell.regime}_v{cell.observed_visits}_{cell.treatment_pattern}_{adherence}"


def _scenario_key(cell: ExperimentCell) -> str:
    adherence = "known" if cell.adherence_known else "unknown"
    return f"{cell.treatment_pattern}__adherence_{adherence}"


def _config_signature(experiment_config: dict[str, object]) -> str:
    payload = json.dumps(experiment_config, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]


def _severity(status: AggregateStatus) -> int:
    return _FAIL_PRIORITY[status]


def _worst_status(statuses: list[AggregateStatus]) -> AggregateStatus:
    if not statuses:
        return "blocked"
    return max(statuses, key=_severity)


def load_acceptance_config(path: str | Path | None = None) -> dict[str, object]:
    target = Path(path) if path is not None else _DEFAULT_CONFIG_PATH
    return json.loads(target.read_text(encoding="utf-8"))


def load_identifiability_cli_output(path: str | Path) -> tuple[dict[str, object], tuple[ExperimentSummary, ...]]:
    payload = json.loads(Path(path).read_text(encoding="utf-8"))
    if payload.get("mode") != "identifiability":
        raise ValueError("acceptance evaluation only supports identifiability_results.json payloads")
    summaries = tuple(
        ExperimentSummary(
            regime=item["regime"],
            observed_visits=item["observed_visits"],
            treatment_pattern=item["treatment_pattern"],
            adherence_known=item["adherence_known"],
            cohort_size=item["cohort_size"],
            beta_c_library_key=item["beta_c_library_key"],
            parameter_recovery_error=item["parameter_recovery_error"],
            al_forecast_mae_mm=item["al_forecast_mae_mm"],
            se_forecast_mae_D=item["se_forecast_mae_D"],
            ranking_stability=item["ranking_stability"],
            low_confidence_rate=item["low_confidence_rate"],
            low_confidence_flags=dict(item["low_confidence_flags"]),
            estimated_parameters=tuple(item["estimated_parameters"]),
            frozen_parameters=tuple(item["frozen_parameters"]),
        )
        for item in payload["summaries"]
    )
    return payload, summaries


def _thresholds_from_config(config: dict[str, object]) -> dict[MetricName, ThresholdSpec]:
    raw_thresholds = config["thresholds"]
    thresholds: dict[MetricName, ThresholdSpec] = {}
    for metric_name, comparator in _THRESHOLD_DIRECTIONS.items():
        item = raw_thresholds[metric_name]
        thresholds[metric_name] = ThresholdSpec(
            metric_name=metric_name,
            comparator=comparator,
            threshold_value=item.get(comparator),
            scientific_status=item["scientific_status"],
            note=item["note"],
        )
    return thresholds


def build_manifest(
    experiment_config: dict[str, object],
    cells: tuple[ExperimentCell, ...] | None = None,
) -> Manifest:
    matrix = build_paper2_matrix()
    index_lookup = {_cell_key(cell): index for index, cell in enumerate(matrix)}
    selected = cells or matrix
    base_seed = int(experiment_config["seed"])
    entries = tuple(
        ManifestEntry(
            index=index_lookup[_cell_key(cell)],
            seed=base_seed + index_lookup[_cell_key(cell)],
            cell=cell,
            cell_key=_cell_key(cell),
        )
        for cell in selected
    )
    return Manifest(
        contract_version="paper2-manifest-v1",
        config_signature=_config_signature(experiment_config),
        experiment_config=experiment_config,
        entries=entries,
    )


def _summary_value(summary: ExperimentSummary, metric_name: MetricName) -> float:
    return float(getattr(summary, metric_name))


def _metric_evaluation(summary: ExperimentSummary, threshold: ThresholdSpec) -> MetricEvaluation:
    value = _summary_value(summary, threshold.metric_name)
    threshold_value = threshold.threshold_value
    if threshold_value is None:
        reason = f"missing_threshold_for_{threshold.metric_name}"
        return MetricEvaluation(
            metric_name=threshold.metric_name,
            metric_value=value,
            comparator=threshold.comparator,
            threshold_value=None,
            status="blocked",
            reason=reason,
        )
    if threshold.comparator == "max":
        if value <= threshold_value:
            status: MetricStatus = "pass"
            reason = f"{threshold.metric_name}_within_max_threshold"
        else:
            status = "fail"
            reason = f"{threshold.metric_name}_exceeds_max_threshold"
    else:
        if value >= threshold_value:
            status = "pass"
            reason = f"{threshold.metric_name}_within_min_threshold"
        else:
            status = "fail"
            reason = f"{threshold.metric_name}_below_min_threshold"
    return MetricEvaluation(
        metric_name=threshold.metric_name,
        metric_value=value,
        comparator=threshold.comparator,
        threshold_value=threshold_value,
        status=status,
        reason=reason,
    )


def _reasons_for_metric(metric: MetricEvaluation) -> list[str]:
    if metric.status == "pass":
        return []
    if metric.threshold_value is None:
        return [metric.reason]
    comparator_symbol = "<=" if metric.comparator == "max" else ">="
    return [
        metric.reason,
        f"{metric.metric_name}={metric.metric_value:.6f} violates {comparator_symbol}{metric.threshold_value:.6f}",
    ]


def evaluate_summaries_against_config(
    summaries: tuple[ExperimentSummary, ...],
    manifest: Manifest,
    config: dict[str, object],
) -> AcceptanceReport:
    thresholds = _thresholds_from_config(config)
    summary_lookup = {_cell_key(ExperimentCell(
        regime=item.regime,
        observed_visits=item.observed_visits,
        treatment_pattern=item.treatment_pattern,
        adherence_known=item.adherence_known,
    )): item for item in summaries}
    cell_results: list[CellAcceptanceResult] = []
    for entry in manifest.entries:
        summary = summary_lookup[entry.cell_key]
        evaluations = tuple(_metric_evaluation(summary, thresholds[name]) for name in thresholds)
        statuses = [item.status for item in evaluations]
        status = _worst_status(statuses)
        reasons: list[str] = []
        for item in evaluations:
            reasons.extend(_reasons_for_metric(item))
        cell_results.append(
            CellAcceptanceResult(
                manifest_entry=entry,
                summary=summary,
                metric_evaluations=evaluations,
                status=status,
                reasons=tuple(sorted(set(reasons))),
            )
        )

    by_regime = aggregate_acceptance_groups(cell_results, key_fn=lambda item: item.summary.regime)
    by_scenario = aggregate_acceptance_groups(
        cell_results,
        key_fn=lambda item: _scenario_key(item.manifest_entry.cell),
    )
    blocking_todos = tuple(
        sorted(
            {
                metric.reason
                for result in cell_results
                for metric in result.metric_evaluations
                if metric.status == "blocked"
            }
        )
    )
    overall_status = _worst_status([item.status for item in cell_results])
    return AcceptanceReport(
        contract_version=config["contract_version"],
        source_doc=config["source_doc"],
        threshold_policy=config["threshold_policy"],
        manifest=manifest,
        thresholds=thresholds,
        overall_status=overall_status,
        cell_results=tuple(cell_results),
        by_regime=by_regime,
        by_scenario=by_scenario,
        blocking_todos=blocking_todos,
    )


def aggregate_acceptance_groups(
    cell_results: list[CellAcceptanceResult] | tuple[CellAcceptanceResult, ...],
    key_fn,
) -> dict[str, GroupAcceptanceResult]:
    buckets: dict[str, list[CellAcceptanceResult]] = {}
    for item in cell_results:
        key = key_fn(item)
        buckets.setdefault(key, []).append(item)
    grouped: dict[str, GroupAcceptanceResult] = {}
    for key, items in sorted(buckets.items()):
        statuses = [item.status for item in items]
        reasons = sorted({reason for item in items for reason in item.reasons})
        grouped[key] = GroupAcceptanceResult(
            group_key=key,
            status=_worst_status(statuses),
            total_cells=len(items),
            pass_count=sum(item.status == "pass" for item in items),
            fail_count=sum(item.status == "fail" for item in items),
            blocked_count=sum(item.status == "blocked" for item in items),
            reasons=tuple(reasons),
        )
    return grouped


def run_acceptance_suite(
    config: dict[str, object],
    cells: tuple[ExperimentCell, ...] | None = None,
) -> tuple[AcceptanceReport, tuple[ExperimentSummary, ...]]:
    experiment_config = dict(config["experiment_config"])
    selected_cells = cells or build_paper2_matrix()
    manifest = build_manifest(experiment_config, cells=selected_cells)
    summaries: list[ExperimentSummary] = []
    for entry in manifest.entries:
        summaries.append(
            run_identifiability_experiment(
                cell=entry.cell,
                cohort_size=int(experiment_config["cohort_size"]),
                seed=entry.seed,
                forecast_visits=int(experiment_config["forecast_visits"]),
                visit_interval_months=int(experiment_config["visit_interval_months"]),
                beta_c_library_key=str(experiment_config["beta_c_library_key"]),
                measurement_noise_al_mm=float(experiment_config["measurement_noise_al_mm"]),
                measurement_noise_se_D=float(experiment_config["measurement_noise_se_D"]),
                measurement_noise_keratometry_D=float(experiment_config["measurement_noise_keratometry_D"]),
                grid_points=int(experiment_config["grid_points"]),
                horizon_months=int(experiment_config["horizon_months"]),
            )
        )
    report = evaluate_summaries_against_config(tuple(summaries), manifest, config)
    return report, tuple(summaries)


def _selected_snapshot_cells(config: dict[str, object]) -> tuple[ExperimentCell, ...]:
    return tuple(
        ExperimentCell(
            regime=item["regime"],
            observed_visits=item["observed_visits"],
            treatment_pattern=item["treatment_pattern"],
            adherence_known=item["adherence_known"],
        )
        for item in config["snapshot"]["selected_cells"]
    )


def build_regression_snapshot(
    report: AcceptanceReport,
    config: dict[str, object],
) -> dict[str, object]:
    round_digits = int(config["snapshot"]["round_digits"])
    selected_keys = {_cell_key(cell) for cell in _selected_snapshot_cells(config)}
    rows = []
    for item in report.cell_results:
        if item.manifest_entry.cell_key not in selected_keys:
            continue
        rows.append(
            {
                "cell_key": item.manifest_entry.cell_key,
                "seed": item.manifest_entry.seed,
                "status": item.status,
                "parameter_recovery_error": round(item.summary.parameter_recovery_error, round_digits),
                "al_forecast_mae_mm": round(item.summary.al_forecast_mae_mm, round_digits),
                "se_forecast_mae_D": round(item.summary.se_forecast_mae_D, round_digits),
                "ranking_stability": round(item.summary.ranking_stability, round_digits),
                "low_confidence_rate": round(item.summary.low_confidence_rate, round_digits),
                "low_confidence_flags": dict(sorted(item.summary.low_confidence_flags.items())),
                "reasons": list(item.reasons),
            }
        )
    return {
        "config_signature": report.manifest.config_signature,
        "contract_version": config["snapshot"]["snapshot_version"],
        "round_digits": round_digits,
        "rows": rows,
        "threshold_policy": report.threshold_policy,
    }


def run_regression_snapshot_suite(config: dict[str, object]) -> dict[str, object]:
    selected_cells = _selected_snapshot_cells(config)
    report, _ = run_acceptance_suite(config, cells=selected_cells)
    return build_regression_snapshot(report, config)


def acceptance_report_markdown(report: AcceptanceReport) -> str:
    lines = [
        "# Paper 2 Acceptance Report",
        "",
        f"- contract_version: `{report.contract_version}`",
        f"- overall_status: `{report.overall_status}`",
        f"- threshold_policy: `{report.threshold_policy}`",
        f"- config_signature: `{report.manifest.config_signature}`",
        "",
        "## By Regime",
    ]
    for key, value in report.by_regime.items():
        lines.append(
            f"- {key}: status={value.status}, pass={value.pass_count}, fail={value.fail_count}, blocked={value.blocked_count}"
        )
    lines.extend(
        [
            "",
            "## By Scenario",
        ]
    )
    for key, value in report.by_scenario.items():
        lines.append(
            f"- {key}: status={value.status}, pass={value.pass_count}, fail={value.fail_count}, blocked={value.blocked_count}"
        )
    lines.extend(
        [
            "",
            "## Blocking TODOs",
        ]
    )
    for item in report.blocking_todos:
        lines.append(f"- {item}")
    return "\n".join(lines) + "\n"
