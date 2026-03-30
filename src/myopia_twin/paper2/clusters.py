from __future__ import annotations

from datetime import date
from typing import Literal, Sequence

BaselinePeriodMode = Literal["month", "quarter", "year"]


def freeze_scope_cluster_id(freeze_scope: str) -> str:
    return f"freeze_scope:{freeze_scope}"


def site_cluster_id(site_id: str | None, freeze_scope: str) -> str:
    if site_id:
        return f"site:{site_id}"
    return f"{freeze_scope_cluster_id(freeze_scope)}:site_unknown"


def baseline_period_label(
    baseline_date: str | date | None,
    mode: BaselinePeriodMode | None,
) -> str | None:
    if baseline_date is None or mode is None:
        return None
    current = baseline_date if isinstance(baseline_date, date) else date.fromisoformat(str(baseline_date))
    if mode == "month":
        return f"{current.year:04d}-{current.month:02d}"
    if mode == "quarter":
        quarter = ((current.month - 1) // 3) + 1
        return f"{current.year:04d}-Q{quarter}"
    if mode == "year":
        return f"{current.year:04d}"
    raise ValueError(f"unsupported baseline period mode: {mode}")


def baseline_period_cluster_id(
    baseline_date: str | date | None,
    mode: BaselinePeriodMode | None,
    *,
    freeze_scope: str,
) -> str | None:
    label = baseline_period_label(baseline_date, mode)
    if label is None:
        return None
    return f"{freeze_scope_cluster_id(freeze_scope)}:baseline_period:{label}"


def build_cluster_manifest_rows(
    patient_rows: Sequence[dict[str, object]],
    *,
    freeze_scope: str,
    baseline_period_mode: BaselinePeriodMode | None = None,
) -> list[dict[str, object]]:
    grouped: dict[tuple[str, str], dict[str, object]] = {}
    for row in patient_rows:
        patient_id = str(row["patient_id"])
        site_id_value = row.get("site_id")
        site_id_value = str(site_id_value) if site_id_value not in (None, "") else None
        eye_series_count = int(row.get("eye_series_count", 0))
        bundle_id = str(row["bundle_id"])
        baseline_date = row.get("baseline_date")
        baseline_label = baseline_period_label(
            str(baseline_date) if baseline_date not in (None, "") else None,
            baseline_period_mode,
        )

        axes: list[tuple[str, str, str | None]] = [
            ("site_id", site_cluster_id(site_id_value, freeze_scope), site_id_value),
            ("freeze_scope", freeze_scope_cluster_id(freeze_scope), None),
        ]
        temporal_cluster_id = baseline_period_cluster_id(
            str(baseline_date) if baseline_date not in (None, "") else None,
            baseline_period_mode,
            freeze_scope=freeze_scope,
        )
        if temporal_cluster_id is not None:
            axes.append(("baseline_period", temporal_cluster_id, None))

        for cluster_axis, cluster_id, cluster_site_id in axes:
            key = (cluster_axis, cluster_id)
            if key not in grouped:
                grouped[key] = {
                    "cluster_axis": cluster_axis,
                    "cluster_id": cluster_id,
                    "site_id": cluster_site_id or "",
                    "freeze_scope": freeze_scope,
                    "baseline_period": baseline_label or "",
                    "patient_ids": set(),
                    "bundle_ids": set(),
                    "eye_series_count": 0,
                }
            grouped[key]["patient_ids"].add(patient_id)
            grouped[key]["bundle_ids"].add(bundle_id)
            grouped[key]["eye_series_count"] += eye_series_count
            if cluster_axis == "site_id" and cluster_site_id:
                grouped[key]["site_id"] = cluster_site_id
            if cluster_axis == "baseline_period" and baseline_label:
                grouped[key]["baseline_period"] = baseline_label

    rows: list[dict[str, object]] = []
    for key in sorted(grouped):
        cluster = grouped[key]
        patient_ids = sorted(cluster["patient_ids"])
        bundle_ids = sorted(cluster["bundle_ids"])
        rows.append(
            {
                "cluster_axis": cluster["cluster_axis"],
                "cluster_id": cluster["cluster_id"],
                "site_id": cluster["site_id"],
                "freeze_scope": cluster["freeze_scope"],
                "baseline_period": cluster["baseline_period"],
                "patient_count": len(patient_ids),
                "bundle_count": len(bundle_ids),
                "eye_series_count": cluster["eye_series_count"],
                "patient_ids": ";".join(patient_ids),
                "bundle_ids": ";".join(bundle_ids),
            }
        )
    return rows
