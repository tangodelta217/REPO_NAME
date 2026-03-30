from __future__ import annotations

import csv
from dataclasses import dataclass
import json
from pathlib import Path
from typing import Any

from myopia_twin.io.patient_loader import normalize_patient_payload
from myopia_twin.io.regime_classifier import classify_patient_regimes
from myopia_twin.paper2.adjudication import (
    AdjudicationRecord,
    adjudicate_eye_series,
    adjudicate_horizon_cell,
    adjudicate_metric_analysis_sets,
    adjudicate_visit,
)
from myopia_twin.paper2.strata import (
    DEFAULT_HORIZONS,
    build_horizon_cells,
)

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
_STATUSES = (
    "included_for_unlock",
    "included_descriptive_only",
    "blocked_pending_adjudication",
    "excluded_from_unlock_dataset",
)
_ADJUDICATION_FIELDNAMES = [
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
_ANALYSIS_POPULATION_FIELDNAMES = [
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


def _load_json(path: str | Path) -> dict[str, Any]:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def _write_json(path: Path, payload: dict[str, object]) -> None:
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")


def _write_csv(path: Path, rows: list[dict[str, object]], fieldnames: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


@dataclass(frozen=True)
class Paper2FreezeBuildOutputs:
    adjudication_table_rows: tuple[dict[str, object], ...]
    analysis_population_table_rows: tuple[dict[str, object], ...]
    exclusion_log_rows: tuple[dict[str, object], ...]
    freeze_manifest: dict[str, object]

    def write_output_dir(self, output_dir: str | Path) -> None:
        root = Path(output_dir)
        root.mkdir(parents=True, exist_ok=True)
        _write_csv(
            root / "adjudication_table.csv",
            list(self.adjudication_table_rows),
            fieldnames=_ADJUDICATION_FIELDNAMES,
        )
        _write_csv(
            root / "analysis_population_table.csv",
            list(self.analysis_population_table_rows),
            fieldnames=_ANALYSIS_POPULATION_FIELDNAMES,
        )
        _write_csv(
            root / "exclusion_log.csv",
            list(self.exclusion_log_rows),
            fieldnames=_ADJUDICATION_FIELDNAMES,
        )
        _write_json(root / "freeze_manifest.json", self.freeze_manifest)


def _load_raw_manifests(paths: tuple[str | Path, ...]) -> tuple[dict[str, Any], ...]:
    return tuple(_load_json(path) for path in paths)


def _global_flags(raw_manifests: tuple[dict[str, Any], ...]) -> dict[str, bool]:
    return {
        "phi_contamination": any(bool(item.get("phi_contamination_detected")) for item in raw_manifests),
        "chronology_failure": any(bool(item.get("chronology_failure_detected")) for item in raw_manifests),
        "adjudication_complete": all(item.get("adjudication_complete", True) is not False for item in raw_manifests),
    }


def _sorted_records(records: list[AdjudicationRecord]) -> list[AdjudicationRecord]:
    return sorted(
        records,
        key=lambda item: (
            item.entity_level,
            item.metric or "",
            item.analysis_track or "",
            item.patient_id,
            item.eye or "",
            item.horizon_months or -1,
            item.entity_id,
        ),
    )


def _visit_id_lookup(qc_summary: dict[str, Any]) -> dict[int, str]:
    visits = qc_summary["visits"]
    return {
        index: str(item["visit_id"])
        for index, item in enumerate(sorted(visits, key=lambda row: (row["visit_date"], row["visit_order"], row["visit_id"])))
    }


def _analysis_population_rows(metric_records: list[AdjudicationRecord]) -> list[dict[str, object]]:
    counts: dict[tuple[str, str, str, int, str, str, str], dict[str, int]] = {}
    for record in metric_records:
        key = (
            record.metric or "",
            record.analysis_track or "",
            record.regime or "",
            int(record.horizon_months or 0),
            record.device_stratum or "",
            record.cycloplegia_stratum or "",
            record.ortho_k_stratum or "",
        )
        counts.setdefault(key, {status: 0 for status in _STATUSES})
        counts[key][record.status] += 1

    rows: list[dict[str, object]] = []
    for metric, tracks in _METRICS_AND_TRACKS.items():
        for track in tracks:
            for regime in ("A", "B", "C", "D"):
                for horizon in DEFAULT_HORIZONS:
                    for device in _DEVICE_STRATA:
                        for cycloplegia in _CYCLOPLEGIA_STRATA:
                            for ortho_k in _ORTHO_K_STRATA:
                                key = (metric, track, regime, horizon, device, cycloplegia, ortho_k)
                                status_counts = counts.get(key, {status: 0 for status in _STATUSES})
                                total = sum(status_counts.values())
                                rows.append(
                                    {
                                        "metric": metric,
                                        "analysis_track": track,
                                        "regime": regime,
                                        "horizon_months": horizon,
                                        "device_stratum": device,
                                        "cycloplegia_stratum": cycloplegia,
                                        "ortho_k_stratum": ortho_k,
                                        "included_for_unlock_count": status_counts["included_for_unlock"],
                                        "included_descriptive_only_count": status_counts["included_descriptive_only"],
                                        "blocked_pending_adjudication_count": status_counts["blocked_pending_adjudication"],
                                        "excluded_from_unlock_dataset_count": status_counts["excluded_from_unlock_dataset"],
                                        "total_count": total,
                                        "empty_stratum": total == 0,
                                    }
                                )
    return rows


def build_paper2_freeze(
    *,
    patient_longitudinal_path: str | Path,
    qc_summary_path: str | Path,
    blocked_cases_path: str | Path,
    provenance_manifest_path: str | Path,
    raw_manifest_paths: tuple[str | Path, ...],
    freeze_label: str | None = None,
    dry_run: bool = False,
) -> Paper2FreezeBuildOutputs:
    if not raw_manifest_paths:
        raise ValueError("at least one raw bundle manifest is required to build a Paper 2 freeze")

    patient_payload = _load_json(patient_longitudinal_path)
    qc_summary = _load_json(qc_summary_path)
    blocked_cases = _load_json(blocked_cases_path)
    provenance_manifest = _load_json(provenance_manifest_path)
    raw_manifests = _load_raw_manifests(raw_manifest_paths)
    flags = _global_flags(raw_manifests)

    record = normalize_patient_payload(patient_payload)
    classification = classify_patient_regimes(record)
    horizon_cells = build_horizon_cells(record, classification)
    visit_lookup = _visit_id_lookup(qc_summary)
    eye_classification_lookup = {item["eye"]: item for item in qc_summary["classification"]["eyes"]}

    visit_adjudications = [
        adjudicate_visit(
            visit,
            patient_id=record.patient_id,
            phi_contamination=flags["phi_contamination"],
            chronology_failure=flags["chronology_failure"],
            adjudication_complete=flags["adjudication_complete"],
        )
        for visit in qc_summary["visits"]
    ]

    eye_series_adjudications = [
        adjudicate_eye_series(
            patient_id=record.patient_id,
            eye_classification=eye_classification_lookup[eye],
            visit_statuses=tuple(visit_adjudications),
            phi_contamination=flags["phi_contamination"],
            chronology_failure=flags["chronology_failure"],
            adjudication_complete=flags["adjudication_complete"],
        )
        for eye in record.available_eyes
    ]

    horizon_adjudications: list[AdjudicationRecord] = []
    metric_adjudications: list[AdjudicationRecord] = []
    for cell in horizon_cells:
        source_visit_ids = tuple(visit_lookup[index] for index in cell.source_visit_indices)
        horizon_record = adjudicate_horizon_cell(
            cell,
            phi_contamination=flags["phi_contamination"],
            chronology_failure=flags["chronology_failure"],
            adjudication_complete=flags["adjudication_complete"],
            source_visit_ids=source_visit_ids,
        )
        horizon_adjudications.append(horizon_record)
        metric_adjudications.extend(
            adjudicate_metric_analysis_sets(
                cell,
                horizon_status=horizon_record,
                phi_contamination=flags["phi_contamination"],
                chronology_failure=flags["chronology_failure"],
                adjudication_complete=flags["adjudication_complete"],
                source_visit_ids=source_visit_ids,
            )
        )

    all_records = _sorted_records(visit_adjudications + eye_series_adjudications + horizon_adjudications + metric_adjudications)
    adjudication_table_rows = [record.to_row() for record in all_records]
    analysis_population_table_rows = _analysis_population_rows(metric_adjudications)
    exclusion_log_rows = [
        record.to_row()
        for record in all_records
        if record.status != "included_for_unlock"
    ]

    freeze_manifest = {
        "contract_version": "paper2-executable-freeze-v1",
        "dry_run": dry_run,
        "freeze_label": freeze_label,
        "input_files": {
            "blocked_cases_json": str(Path(blocked_cases_path)),
            "patient_longitudinal_json": str(Path(patient_longitudinal_path)),
            "provenance_manifest_json": str(Path(provenance_manifest_path)),
            "qc_summary_json": str(Path(qc_summary_path)),
            "raw_manifest_jsons": [str(Path(path)) for path in raw_manifest_paths],
        },
        "patient_id": record.patient_id,
        "counts": {
            "raw_manifest_count": len(raw_manifests),
            "visit_adjudications": len(visit_adjudications),
            "eye_series_adjudications": len(eye_series_adjudications),
            "horizon_cell_adjudications": len(horizon_adjudications),
            "metric_analysis_adjudications": len(metric_adjudications),
            "exclusion_log_rows": len(exclusion_log_rows),
            "analysis_population_rows": len(analysis_population_table_rows),
        },
        "global_flags": {
            "adjudication_complete": flags["adjudication_complete"],
            "chronology_failure_detected": flags["chronology_failure"],
            "empty_strata_not_collapsed": True,
            "phi_contamination_detected": flags["phi_contamination"],
        },
        "classification": classification.to_json_dict(),
        "blocked_cases_summary": blocked_cases.get("summary"),
        "source_bundle_status": provenance_manifest.get("bundle_status"),
        "output_files": {
            "adjudication_table_csv": "adjudication_table.csv",
            "analysis_population_table_csv": "analysis_population_table.csv",
            "exclusion_log_csv": "exclusion_log.csv",
            "freeze_manifest_json": "freeze_manifest.json",
        },
        "reproducibility_note": "Deterministic ordering is enforced for adjudication rows, manifests, and population tables. Empty strata are emitted explicitly.",
    }

    return Paper2FreezeBuildOutputs(
        adjudication_table_rows=tuple(adjudication_table_rows),
        analysis_population_table_rows=tuple(analysis_population_table_rows),
        exclusion_log_rows=tuple(exclusion_log_rows),
        freeze_manifest=freeze_manifest,
    )
