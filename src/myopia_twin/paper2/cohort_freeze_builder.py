from __future__ import annotations

import csv
from dataclasses import dataclass
from datetime import date
import json
from pathlib import Path
from typing import Any

from myopia_twin.io.patient_loader import normalize_patient_payload
from myopia_twin.paper2.clusters import (
    BaselinePeriodMode,
    baseline_period_cluster_id,
    baseline_period_label,
    build_cluster_manifest_rows,
    freeze_scope_cluster_id,
    site_cluster_id,
)
from myopia_twin.paper2.freeze_builder import build_paper2_freeze

_REQUIRED_FILENAMES = {
    "patient_longitudinal_json": "patient_longitudinal.json",
    "qc_summary_json": "qc_summary.json",
    "blocked_cases_json": "blocked_cases.json",
    "provenance_manifest_json": "provenance_manifest.json",
    "raw_bundle_manifest_json": "raw_bundle_manifest.json",
}
_METRICS_AND_TRACKS = {
    "parameter_recovery_error": ("synthetic_replay_required",),
    "AL_forecast_MAE_mm": ("scientific",),
    "SE_forecast_MAE_D": ("scientific",),
    "ranking_stability": ("primary_D", "sensitivity_only"),
    "low_confidence_rate": ("operational", "scientific"),
}
_DEVICE_STRATA = ("same_device", "harmonized_device", "mixed_unharmonized")
_CYCLOPLEGIA_STRATA = ("cycloplegic_canonical", "noncanonical")
_ORTHO_K_STRATA = (
    "no_current_or_recent_ortho_k",
    "current_or_recent_ortho_k_with_complete_washout_and_no_contamination",
    "ortho_k_blocked_from_unlock",
)
_ANALYSIS_FIELDNAMES = [
    "denominator_level",
    "metric",
    "analysis_track",
    "regime",
    "horizon_months",
    "device_stratum",
    "cycloplegia_stratum",
    "ortho_k_stratum",
    "included_for_unlock_count",
    "included_descriptive_only_count",
    "blocked_pending_adjudication_count",
    "excluded_from_unlock_dataset_count",
    "total_count",
    "empty_stratum",
]
_ADJUDICATION_FIELDNAMES = [
    "source_bundle_id",
    "site_id",
    "site_cluster_id",
    "freeze_scope",
    "analysis_track",
    "cycloplegia_stratum",
    "device_stratum",
    "entity_id",
    "entity_level",
    "eye",
    "fit_supported",
    "horizon_months",
    "metric",
    "ortho_k_stratum",
    "patient_id",
    "reason_codes",
    "regime",
    "source_visit_ids",
    "status",
]
_PATIENT_INDEX_FIELDNAMES = [
    "bundle_id",
    "patient_id",
    "study_subject_id",
    "site_id",
    "site_cluster_id",
    "freeze_scope",
    "freeze_scope_cluster_id",
    "baseline_date",
    "baseline_period",
    "baseline_period_cluster_id",
    "eye_series_count",
    "visit_count",
    "visit_ids",
    "source_bundle_status",
    "patient_longitudinal_json",
    "qc_summary_json",
    "blocked_cases_json",
    "provenance_manifest_json",
    "raw_bundle_manifest_json",
]
_CLUSTER_FIELDNAMES = [
    "cluster_axis",
    "cluster_id",
    "site_id",
    "freeze_scope",
    "baseline_period",
    "patient_count",
    "bundle_count",
    "eye_series_count",
    "patient_ids",
    "bundle_ids",
]
_DENOMINATOR_FIELDNAMES = [
    "metric",
    "analysis_track",
    "regime",
    "horizon_months",
    "device_stratum",
    "cycloplegia_stratum",
    "ortho_k_stratum",
    "eye_series_count",
    "included_for_unlock_eye_series_count",
    "patient_count",
    "included_for_unlock_patient_count",
    "site_cluster_count",
    "included_for_unlock_site_cluster_count",
    "empty_stratum",
]


def _load_json(path: str | Path) -> dict[str, Any]:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def _load_manifest(path: str | Path) -> dict[str, Any]:
    target = Path(path)
    if target.suffix.lower() == ".json":
        return _load_json(target)
    if target.suffix.lower() in {".yaml", ".yml"}:
        try:
            import yaml  # type: ignore
        except ModuleNotFoundError as exc:
            raise RuntimeError("YAML manifest support requires PyYAML to be installed") from exc
        with target.open(encoding="utf-8") as handle:
            loaded = yaml.safe_load(handle)
        if not isinstance(loaded, dict):
            raise ValueError("cohort manifest must deserialize to a mapping")
        return loaded
    raise ValueError(f"unsupported cohort manifest format: {target}")


def _write_json(path: Path, payload: dict[str, object]) -> None:
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")


def _write_csv(path: Path, rows: list[dict[str, object]], fieldnames: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def _resolve_path(base: Path, value: str | Path) -> Path:
    candidate = Path(value)
    if candidate.is_absolute():
        return candidate
    return (base / candidate).resolve()


@dataclass(frozen=True)
class CanonicalBundlePaths:
    bundle_id: str
    patient_longitudinal_path: Path
    qc_summary_path: Path
    blocked_cases_path: Path
    provenance_manifest_path: Path
    raw_bundle_manifest_path: Path


@dataclass(frozen=True)
class CohortFreezeBuildOutputs:
    patient_index_rows: tuple[dict[str, object], ...]
    cluster_manifest_rows: tuple[dict[str, object], ...]
    adjudication_table_rows: tuple[dict[str, object], ...]
    analysis_population_table_rows: tuple[dict[str, object], ...]
    exclusion_log_rows: tuple[dict[str, object], ...]
    denominator_summary_rows: tuple[dict[str, object], ...]
    cohort_freeze_manifest: dict[str, object]

    def write_output_dir(self, output_dir: str | Path) -> None:
        root = Path(output_dir)
        root.mkdir(parents=True, exist_ok=True)
        _write_json(root / "cohort_freeze_manifest.json", self.cohort_freeze_manifest)
        _write_csv(root / "patient_index.csv", list(self.patient_index_rows), _PATIENT_INDEX_FIELDNAMES)
        _write_csv(root / "cluster_manifest.csv", list(self.cluster_manifest_rows), _CLUSTER_FIELDNAMES)
        _write_csv(root / "cohort_adjudication_table.csv", list(self.adjudication_table_rows), _ADJUDICATION_FIELDNAMES)
        _write_csv(
            root / "cohort_analysis_population_table.csv",
            list(self.analysis_population_table_rows),
            _ANALYSIS_FIELDNAMES,
        )
        _write_csv(root / "cohort_exclusion_log.csv", list(self.exclusion_log_rows), _ADJUDICATION_FIELDNAMES)
        _write_csv(
            root / "cohort_denominator_summary.csv",
            list(self.denominator_summary_rows),
            _DENOMINATOR_FIELDNAMES,
        )


def _bundle_from_dir(bundle_dir: Path) -> CanonicalBundlePaths:
    resolved = bundle_dir.resolve()
    missing = [
        filename
        for filename in _REQUIRED_FILENAMES.values()
        if not (resolved / filename).exists()
    ]
    if missing:
        raise FileNotFoundError(f"bundle directory {resolved} is missing required files: {', '.join(sorted(missing))}")
    return CanonicalBundlePaths(
        bundle_id=resolved.name,
        patient_longitudinal_path=resolved / _REQUIRED_FILENAMES["patient_longitudinal_json"],
        qc_summary_path=resolved / _REQUIRED_FILENAMES["qc_summary_json"],
        blocked_cases_path=resolved / _REQUIRED_FILENAMES["blocked_cases_json"],
        provenance_manifest_path=resolved / _REQUIRED_FILENAMES["provenance_manifest_json"],
        raw_bundle_manifest_path=resolved / _REQUIRED_FILENAMES["raw_bundle_manifest_json"],
    )


def _bundle_from_manifest_entry(entry: str | dict[str, Any], manifest_base: Path) -> CanonicalBundlePaths:
    if isinstance(entry, str):
        return _bundle_from_dir(_resolve_path(manifest_base, entry))
    if not isinstance(entry, dict):
        raise ValueError("bundle manifest entries must be either strings or mappings")

    bundle_dir = None
    if entry.get("bundle_dir"):
        bundle_dir = _resolve_path(manifest_base, str(entry["bundle_dir"]))

    def _path(key: str) -> Path:
        if entry.get(key):
            return _resolve_path(manifest_base, str(entry[key]))
        if bundle_dir is not None:
            return bundle_dir / _REQUIRED_FILENAMES[key]
        raise ValueError(f"bundle manifest entry is missing required path: {key}")

    bundle_id = str(entry.get("bundle_id") or (bundle_dir.name if bundle_dir is not None else _path("patient_longitudinal_json").parent.name))
    return CanonicalBundlePaths(
        bundle_id=bundle_id,
        patient_longitudinal_path=_path("patient_longitudinal_json"),
        qc_summary_path=_path("qc_summary_json"),
        blocked_cases_path=_path("blocked_cases_json"),
        provenance_manifest_path=_path("provenance_manifest_json"),
        raw_bundle_manifest_path=_path("raw_bundle_manifest_json"),
    )


def _discover_bundles(input_dir: str | Path) -> tuple[CanonicalBundlePaths, ...]:
    root = Path(input_dir).resolve()
    candidates = sorted({path.parent.resolve() for path in root.rglob("patient_longitudinal.json")})
    bundles = [bundle for bundle in (_bundle_from_dir(candidate) for candidate in candidates) if bundle]
    if not bundles:
        raise FileNotFoundError(f"no canonical bundle directories found under {root}")
    return tuple(sorted(bundles, key=lambda item: (item.bundle_id, str(item.patient_longitudinal_path))))


def _bundle_paths_from_inputs(
    *,
    input_dir: str | Path | None = None,
    manifest_path: str | Path | None = None,
) -> tuple[tuple[CanonicalBundlePaths, ...], str | None, BaselinePeriodMode | None, str | None]:
    if (input_dir is None) == (manifest_path is None):
        raise ValueError("pass exactly one of input_dir or manifest_path")
    if manifest_path is not None:
        manifest = _load_manifest(manifest_path)
        bundles_raw = manifest.get("bundles")
        if not isinstance(bundles_raw, list) or not bundles_raw:
            raise ValueError("cohort manifest must provide a non-empty bundles list")
        base = Path(manifest_path).resolve().parent
        bundles = tuple(
            sorted(
                (_bundle_from_manifest_entry(entry, base) for entry in bundles_raw),
                key=lambda item: (item.bundle_id, str(item.patient_longitudinal_path)),
            )
        )
        baseline_mode = manifest.get("baseline_period_mode")
        if baseline_mode is not None and baseline_mode not in {"month", "quarter", "year"}:
            raise ValueError("baseline_period_mode must be one of: month, quarter, year")
        return bundles, str(manifest.get("freeze_scope") or ""), baseline_mode, str(Path(manifest_path).resolve())
    bundles = _discover_bundles(input_dir)
    return bundles, "", None, str(Path(input_dir).resolve())


def _visit_ids(qc_summary: dict[str, Any]) -> tuple[str, ...]:
    visits = qc_summary.get("visits", [])
    return tuple(
        sorted(
            str(item["visit_id"])
            for item in visits
            if item.get("visit_id") is not None
        )
    )


def _single_site_id(provenance_manifest: dict[str, Any]) -> str | None:
    site_ids = tuple(
        sorted(
            str(item)
            for item in provenance_manifest.get("site_ids", [])
            if item not in (None, "")
        )
    )
    if len(site_ids) > 1:
        raise ValueError("canonical patient bundle cannot span multiple site_id values")
    return site_ids[0] if site_ids else None


def _baseline_date(patient_payload: dict[str, Any]) -> str | None:
    visits = patient_payload.get("visits", [])
    if not visits:
        return None
    visit_dates = [str(item["visit_date"]) for item in visits if item.get("visit_date")]
    if not visit_dates:
        return None
    return min(visit_dates)


def _cohort_analysis_population_rows(
    single_freeze_rows: tuple[tuple[dict[str, object], ...], ...],
) -> list[dict[str, object]]:
    totals: dict[tuple[str, str, str, int, str, str, str], dict[str, int]] = {}
    for rows in single_freeze_rows:
        for row in rows:
            key = (
                str(row["metric"]),
                str(row["analysis_track"]),
                str(row["regime"]),
                int(row["horizon_months"]),
                str(row["device_stratum"]),
                str(row["cycloplegia_stratum"]),
                str(row["ortho_k_stratum"]),
            )
            bucket = totals.setdefault(
                key,
                {
                    "included_for_unlock_count": 0,
                    "included_descriptive_only_count": 0,
                    "blocked_pending_adjudication_count": 0,
                    "excluded_from_unlock_dataset_count": 0,
                },
            )
            for field in (
                "included_for_unlock_count",
                "included_descriptive_only_count",
                "blocked_pending_adjudication_count",
                "excluded_from_unlock_dataset_count",
            ):
                bucket[field] += int(row[field])

    rows: list[dict[str, object]] = []
    for key in sorted(totals):
        metric, track, regime, horizon, device, cycloplegia, ortho_k = key
        bucket = totals[key]
        total = sum(bucket.values())
        rows.append(
            {
                "denominator_level": "eye_series",
                "metric": metric,
                "analysis_track": track,
                "regime": regime,
                "horizon_months": horizon,
                "device_stratum": device,
                "cycloplegia_stratum": cycloplegia,
                "ortho_k_stratum": ortho_k,
                "included_for_unlock_count": bucket["included_for_unlock_count"],
                "included_descriptive_only_count": bucket["included_descriptive_only_count"],
                "blocked_pending_adjudication_count": bucket["blocked_pending_adjudication_count"],
                "excluded_from_unlock_dataset_count": bucket["excluded_from_unlock_dataset_count"],
                "total_count": total,
                "empty_stratum": total == 0,
            }
        )
    return rows


def _cohort_denominator_summary(
    metric_records: list[dict[str, object]],
) -> list[dict[str, object]]:
    grouped: dict[tuple[str, str, str, int, str, str, str], list[dict[str, object]]] = {}
    for record in metric_records:
        key = (
            str(record["metric"]),
            str(record["analysis_track"]),
            str(record["regime"]),
            int(record["horizon_months"]),
            str(record["device_stratum"]),
            str(record["cycloplegia_stratum"]),
            str(record["ortho_k_stratum"]),
        )
        grouped.setdefault(key, []).append(record)

    rows: list[dict[str, object]] = []
    for metric, tracks in _METRICS_AND_TRACKS.items():
        for track in tracks:
            horizons = (0,) if metric == "low_confidence_rate" and track == "operational" else (12, 24, 36)
            for regime in ("A", "B", "C", "D"):
                for horizon in horizons:
                    for device in _DEVICE_STRATA:
                        for cycloplegia in _CYCLOPLEGIA_STRATA:
                            for ortho_k in _ORTHO_K_STRATA:
                                key = (metric, track, regime, horizon, device, cycloplegia, ortho_k)
                                items = grouped.get(key, [])
                                included = [item for item in items if item["status"] == "included_for_unlock"]
                                rows.append(
                                    {
                                        "metric": metric,
                                        "analysis_track": track,
                                        "regime": regime,
                                        "horizon_months": horizon,
                                        "device_stratum": device,
                                        "cycloplegia_stratum": cycloplegia,
                                        "ortho_k_stratum": ortho_k,
                                        "eye_series_count": len(items),
                                        "included_for_unlock_eye_series_count": len(included),
                                        "patient_count": len({str(item["patient_id"]) for item in items}),
                                        "included_for_unlock_patient_count": len({str(item["patient_id"]) for item in included}),
                                        "site_cluster_count": len({str(item["site_cluster_id"]) for item in items}),
                                        "included_for_unlock_site_cluster_count": len({str(item["site_cluster_id"]) for item in included}),
                                        "empty_stratum": len(items) == 0,
                                    }
                                )
    return rows


def build_paper2_cohort_freeze(
    *,
    input_dir: str | Path | None = None,
    manifest_path: str | Path | None = None,
    freeze_label: str | None = None,
    dry_run: bool = False,
) -> CohortFreezeBuildOutputs:
    bundle_paths, manifest_scope, baseline_period_mode, input_source = _bundle_paths_from_inputs(
        input_dir=input_dir,
        manifest_path=manifest_path,
    )
    if not bundle_paths:
        raise ValueError("cohort freeze requires at least one canonical bundle")

    freeze_scope = freeze_label or manifest_scope or "cohort"
    seen_patient_ids: set[str] = set()
    seen_visit_ids: set[str] = set()
    patient_index_rows: list[dict[str, object]] = []
    adjudication_rows: list[dict[str, object]] = []
    exclusion_rows: list[dict[str, object]] = []
    metric_rows: list[dict[str, object]] = []
    single_analysis_rows: list[tuple[dict[str, object], ...]] = []
    chronology_failure_detected = False
    adjudication_complete = True

    for bundle in bundle_paths:
        patient_payload = _load_json(bundle.patient_longitudinal_path)
        qc_summary = _load_json(bundle.qc_summary_path)
        blocked_cases = _load_json(bundle.blocked_cases_path)
        provenance_manifest = _load_json(bundle.provenance_manifest_path)
        raw_manifest = _load_json(bundle.raw_bundle_manifest_path)

        if raw_manifest.get("phi_contamination_detected"):
            raise ValueError(f"bundle {bundle.bundle_id} is not eligible for cohort freeze because phi_contamination_detected=true")

        record = normalize_patient_payload(patient_payload, source_path=bundle.patient_longitudinal_path)
        patient_id = record.patient_id
        if patient_id in seen_patient_ids:
            raise ValueError(f"duplicate patient_id detected across cohort bundles: {patient_id}")
        seen_patient_ids.add(patient_id)

        if qc_summary.get("patient_id") not in (None, patient_id):
            raise ValueError(f"qc_summary patient_id mismatch for bundle {bundle.bundle_id}")
        if blocked_cases.get("patient_id") not in (None, patient_id):
            raise ValueError(f"blocked_cases patient_id mismatch for bundle {bundle.bundle_id}")
        if provenance_manifest.get("patient_id") not in (None, patient_id):
            raise ValueError(f"provenance_manifest patient_id mismatch for bundle {bundle.bundle_id}")

        visit_ids = tuple(str(item) for item in provenance_manifest.get("visit_ids", []) if item not in (None, ""))
        qc_visit_ids = _visit_ids(qc_summary)
        if visit_ids and tuple(sorted(visit_ids)) != qc_visit_ids:
            raise ValueError(f"visit_id mismatch between qc_summary and provenance_manifest for bundle {bundle.bundle_id}")
        canonical_visit_ids = qc_visit_ids if qc_visit_ids else tuple(sorted(visit_ids))
        collisions = sorted(set(canonical_visit_ids).intersection(seen_visit_ids))
        if collisions:
            raise ValueError(f"duplicate visit_id detected across cohort bundles: {', '.join(collisions)}")
        seen_visit_ids.update(canonical_visit_ids)

        site_id_value = _single_site_id(provenance_manifest)
        baseline_date = _baseline_date(patient_payload)
        baseline_period = baseline_period_label(baseline_date, baseline_period_mode)
        site_cluster_value = site_cluster_id(site_id_value, freeze_scope)
        freeze_scope_cluster_value = freeze_scope_cluster_id(freeze_scope)
        baseline_period_cluster_value = baseline_period_cluster_id(
            baseline_date,
            baseline_period_mode,
            freeze_scope=freeze_scope,
        )
        chronology_failure_detected = chronology_failure_detected or bool(raw_manifest.get("chronology_failure_detected"))
        adjudication_complete = adjudication_complete and (raw_manifest.get("adjudication_complete", True) is not False)

        single_freeze = build_paper2_freeze(
            patient_longitudinal_path=bundle.patient_longitudinal_path,
            qc_summary_path=bundle.qc_summary_path,
            blocked_cases_path=bundle.blocked_cases_path,
            provenance_manifest_path=bundle.provenance_manifest_path,
            raw_manifest_paths=(bundle.raw_bundle_manifest_path,),
            freeze_label=f"{freeze_scope}:{patient_id}",
            dry_run=dry_run,
        )

        for row in single_freeze.adjudication_table_rows:
            merged_row = {
                "source_bundle_id": bundle.bundle_id,
                "site_id": site_id_value or "",
                "site_cluster_id": site_cluster_value,
                "freeze_scope": freeze_scope,
            }
            merged_row.update(row)
            adjudication_rows.append(merged_row)
            if row["entity_level"] == "metric_analysis_set":
                metric_rows.append(merged_row)
        for row in single_freeze.exclusion_log_rows:
            merged_row = {
                "source_bundle_id": bundle.bundle_id,
                "site_id": site_id_value or "",
                "site_cluster_id": site_cluster_value,
                "freeze_scope": freeze_scope,
            }
            merged_row.update(row)
            exclusion_rows.append(merged_row)

        single_analysis_rows.append(single_freeze.analysis_population_table_rows)
        patient_index_rows.append(
            {
                "bundle_id": bundle.bundle_id,
                "patient_id": patient_id,
                "study_subject_id": provenance_manifest.get("study_subject_id", ""),
                "site_id": site_id_value or "",
                "site_cluster_id": site_cluster_value,
                "freeze_scope": freeze_scope,
                "freeze_scope_cluster_id": freeze_scope_cluster_value,
                "baseline_date": baseline_date or "",
                "baseline_period": baseline_period or "",
                "baseline_period_cluster_id": baseline_period_cluster_value or "",
                "eye_series_count": len(record.available_eyes),
                "visit_count": len(record.visits),
                "visit_ids": ";".join(canonical_visit_ids),
                "source_bundle_status": provenance_manifest.get("bundle_status", ""),
                "patient_longitudinal_json": str(bundle.patient_longitudinal_path.resolve()),
                "qc_summary_json": str(bundle.qc_summary_path.resolve()),
                "blocked_cases_json": str(bundle.blocked_cases_path.resolve()),
                "provenance_manifest_json": str(bundle.provenance_manifest_path.resolve()),
                "raw_bundle_manifest_json": str(bundle.raw_bundle_manifest_path.resolve()),
            }
        )

    patient_index_rows = sorted(patient_index_rows, key=lambda item: (str(item["patient_id"]), str(item["bundle_id"])))
    cluster_manifest_rows = build_cluster_manifest_rows(
        patient_index_rows,
        freeze_scope=freeze_scope,
        baseline_period_mode=baseline_period_mode,
    )
    adjudication_rows = sorted(
        adjudication_rows,
        key=lambda item: (
            str(item["entity_level"]),
            str(item.get("metric") or ""),
            str(item.get("analysis_track") or ""),
            str(item["patient_id"]),
            str(item.get("eye") or ""),
            int(item.get("horizon_months") or -1),
            str(item["entity_id"]),
        ),
    )
    exclusion_rows = sorted(
        exclusion_rows,
        key=lambda item: (
            str(item["status"]),
            str(item["patient_id"]),
            str(item.get("metric") or ""),
            str(item["entity_id"]),
        ),
    )
    analysis_population_rows = _cohort_analysis_population_rows(tuple(single_analysis_rows))
    denominator_summary_rows = _cohort_denominator_summary(metric_rows)

    cohort_manifest = {
        "contract_version": "paper2-cohort-freeze-v1",
        "dry_run": dry_run,
        "freeze_label": freeze_label,
        "freeze_scope": freeze_scope,
        "baseline_period_mode": baseline_period_mode,
        "input_source": input_source,
        "counts": {
            "bundle_count": len(bundle_paths),
            "patient_count": len(patient_index_rows),
            "unique_visit_count": len(seen_visit_ids),
            "unique_site_count": len({str(item["site_id"]) for item in patient_index_rows if item["site_id"]}),
            "site_cluster_count": len({str(item["site_cluster_id"]) for item in patient_index_rows}),
            "cluster_manifest_rows": len(cluster_manifest_rows),
            "cohort_adjudication_rows": len(adjudication_rows),
            "cohort_analysis_population_rows": len(analysis_population_rows),
            "cohort_exclusion_log_rows": len(exclusion_rows),
            "cohort_denominator_summary_rows": len(denominator_summary_rows),
        },
        "global_flags": {
            "adjudication_complete": adjudication_complete,
            "chronology_failure_detected": chronology_failure_detected,
            "empty_strata_not_collapsed": True,
            "phi_contamination_detected": False,
            "denominator_levels_visible": True,
        },
        "output_files": {
            "cohort_freeze_manifest_json": "cohort_freeze_manifest.json",
            "patient_index_csv": "patient_index.csv",
            "cluster_manifest_csv": "cluster_manifest.csv",
            "cohort_adjudication_table_csv": "cohort_adjudication_table.csv",
            "cohort_analysis_population_table_csv": "cohort_analysis_population_table.csv",
            "cohort_exclusion_log_csv": "cohort_exclusion_log.csv",
            "cohort_denominator_summary_csv": "cohort_denominator_summary.csv",
        },
        "reproducibility_note": "Bundle ingestion, patient indexing, cluster manifests, adjudication rows, and denominator summaries are emitted in deterministic sorted order. Empty strata remain explicit and patient/site denominators remain separated.",
    }

    return CohortFreezeBuildOutputs(
        patient_index_rows=tuple(patient_index_rows),
        cluster_manifest_rows=tuple(cluster_manifest_rows),
        adjudication_table_rows=tuple(adjudication_rows),
        analysis_population_table_rows=tuple(analysis_population_rows),
        exclusion_log_rows=tuple(exclusion_rows),
        denominator_summary_rows=tuple(denominator_summary_rows),
        cohort_freeze_manifest=cohort_manifest,
    )
