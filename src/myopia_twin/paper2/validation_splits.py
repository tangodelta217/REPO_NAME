from __future__ import annotations

import csv
from dataclasses import dataclass
import json
from pathlib import Path
from typing import Literal

SplitPolicy = Literal["temporal", "iecv", "both"]
SplitType = Literal["temporal_holdout", "leave_one_site_cluster_out", "leave_one_freeze_scope_out"]

_METRICS = {"AL_forecast_MAE_mm", "SE_forecast_MAE_D", "low_confidence_rate"}
_FIELDNAMES = [
    "fold_id",
    "split_type",
    "train_scope",
    "test_scope",
    "site_cluster_count_train",
    "site_cluster_count_test",
    "patient_count_train",
    "patient_count_test",
    "evaluable_eye_series_count_train",
    "evaluable_eye_series_count_test",
    "insufficiency_flags",
]


def _load_json(path: Path) -> dict[str, object]:
    return json.loads(path.read_text(encoding="utf-8"))


def _load_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


@dataclass(frozen=True)
class ValidationFold:
    fold_id: str
    split_type: SplitType
    train_scope: str
    test_scope: str
    site_cluster_count_train: int
    site_cluster_count_test: int
    patient_count_train: int
    patient_count_test: int
    evaluable_eye_series_count_train: int
    evaluable_eye_series_count_test: int
    insufficiency_flags: tuple[str, ...]
    train_patient_ids: tuple[str, ...]
    test_patient_ids: tuple[str, ...]

    def to_row(self) -> dict[str, object]:
        return {
            "fold_id": self.fold_id,
            "split_type": self.split_type,
            "train_scope": self.train_scope,
            "test_scope": self.test_scope,
            "site_cluster_count_train": self.site_cluster_count_train,
            "site_cluster_count_test": self.site_cluster_count_test,
            "patient_count_train": self.patient_count_train,
            "patient_count_test": self.patient_count_test,
            "evaluable_eye_series_count_train": self.evaluable_eye_series_count_train,
            "evaluable_eye_series_count_test": self.evaluable_eye_series_count_test,
            "insufficiency_flags": ";".join(self.insufficiency_flags),
        }


@dataclass(frozen=True)
class ValidationSplitOutputs:
    validation_split_manifest: dict[str, object]
    fold_rows: tuple[dict[str, object], ...]
    folds: tuple[ValidationFold, ...]


def _patient_rows(cohort_freeze_dir: Path) -> list[dict[str, str]]:
    rows = _load_csv(cohort_freeze_dir / "patient_index.csv")
    return sorted(rows, key=lambda item: (item["patient_id"], item["bundle_id"]))


def _metric_adjudication_rows(cohort_freeze_dir: Path) -> list[dict[str, str]]:
    rows = _load_csv(cohort_freeze_dir / "cohort_adjudication_table.csv")
    return [
        row
        for row in rows
        if row["entity_level"] == "metric_analysis_set"
        and row["metric"] in _METRICS
    ]


def _unique_evaluable_cells(
    rows: list[dict[str, str]],
    patient_ids: set[str],
) -> int:
    cells = {
        (
            row["patient_id"],
            row["eye"],
            row["horizon_months"],
            row["device_stratum"],
            row["cycloplegia_stratum"],
            row["ortho_k_stratum"],
        )
        for row in rows
        if row["patient_id"] in patient_ids and row["status"] == "included_for_unlock"
    }
    return len(cells)


def _site_cluster_count(rows: list[dict[str, str]], patient_ids: set[str]) -> int:
    return len({row["site_cluster_id"] for row in rows if row["patient_id"] in patient_ids and row["site_cluster_id"]})


def _make_fold(
    *,
    fold_id: str,
    split_type: SplitType,
    train_scope: str,
    test_scope: str,
    patient_rows: list[dict[str, str]],
    adjudication_rows: list[dict[str, str]],
    train_patient_ids: set[str],
    test_patient_ids: set[str],
    min_test_eye_series: int,
    min_site_clusters: int,
) -> ValidationFold:
    patient_site_lookup = {row["patient_id"]: row["site_cluster_id"] for row in patient_rows}
    site_cluster_count_train = len({patient_site_lookup[pid] for pid in train_patient_ids if patient_site_lookup.get(pid)})
    site_cluster_count_test = len({patient_site_lookup[pid] for pid in test_patient_ids if patient_site_lookup.get(pid)})
    evaluable_train = _unique_evaluable_cells(adjudication_rows, train_patient_ids)
    evaluable_test = _unique_evaluable_cells(adjudication_rows, test_patient_ids)

    insufficiency_flags: list[str] = []
    if not train_patient_ids:
        insufficiency_flags.append("empty_train_scope")
    if not test_patient_ids:
        insufficiency_flags.append("empty_test_scope")
    if evaluable_test < min_test_eye_series:
        insufficiency_flags.append("insufficient_test_eye_series")
    if split_type in {"leave_one_site_cluster_out", "leave_one_freeze_scope_out"} and site_cluster_count_train < min_site_clusters:
        insufficiency_flags.append("insufficient_site_clusters_for_iecv")

    return ValidationFold(
        fold_id=fold_id,
        split_type=split_type,
        train_scope=train_scope,
        test_scope=test_scope,
        site_cluster_count_train=site_cluster_count_train,
        site_cluster_count_test=site_cluster_count_test,
        patient_count_train=len(train_patient_ids),
        patient_count_test=len(test_patient_ids),
        evaluable_eye_series_count_train=evaluable_train,
        evaluable_eye_series_count_test=evaluable_test,
        insufficiency_flags=tuple(sorted(set(insufficiency_flags))),
        train_patient_ids=tuple(sorted(train_patient_ids)),
        test_patient_ids=tuple(sorted(test_patient_ids)),
    )


def _temporal_folds(
    *,
    patient_rows: list[dict[str, str]],
    adjudication_rows: list[dict[str, str]],
    min_test_eye_series: int,
    min_site_clusters: int,
) -> list[ValidationFold]:
    period_label_by_patient = {
        row["patient_id"]: (row["baseline_period"] or row["baseline_date"])
        for row in patient_rows
    }
    periods = sorted({label for label in period_label_by_patient.values() if label})
    if not periods:
        periods = ["baseline_period_unknown"]
        for row in patient_rows:
            period_label_by_patient[row["patient_id"]] = "baseline_period_unknown"

    folds: list[ValidationFold] = []
    all_patient_ids = {row["patient_id"] for row in patient_rows}
    for index, period in enumerate(periods):
        test_patient_ids = {patient_id for patient_id, label in period_label_by_patient.items() if label == period}
        train_patient_ids = all_patient_ids - test_patient_ids if index > 0 else set()
        folds.append(
            _make_fold(
                fold_id=f"temporal-{index + 1:02d}",
                split_type="temporal_holdout",
                train_scope=";".join(sorted({label for label in periods[:index]})) or "none",
                test_scope=period,
                patient_rows=patient_rows,
                adjudication_rows=adjudication_rows,
                train_patient_ids=train_patient_ids,
                test_patient_ids=test_patient_ids,
                min_test_eye_series=min_test_eye_series,
                min_site_clusters=min_site_clusters,
            )
        )
    return folds


def _iecv_site_cluster_folds(
    *,
    patient_rows: list[dict[str, str]],
    adjudication_rows: list[dict[str, str]],
    min_test_eye_series: int,
    min_site_clusters: int,
) -> list[ValidationFold]:
    clusters = sorted({row["site_cluster_id"] for row in patient_rows if row["site_cluster_id"]})
    all_patient_ids = {row["patient_id"] for row in patient_rows}
    folds: list[ValidationFold] = []
    for index, cluster_id in enumerate(clusters):
        test_patient_ids = {row["patient_id"] for row in patient_rows if row["site_cluster_id"] == cluster_id}
        train_patient_ids = all_patient_ids - test_patient_ids
        folds.append(
            _make_fold(
                fold_id=f"iecv-site-{index + 1:02d}",
                split_type="leave_one_site_cluster_out",
                train_scope=";".join(sorted(set(clusters) - {cluster_id})) or "none",
                test_scope=cluster_id,
                patient_rows=patient_rows,
                adjudication_rows=adjudication_rows,
                train_patient_ids=train_patient_ids,
                test_patient_ids=test_patient_ids,
                min_test_eye_series=min_test_eye_series,
                min_site_clusters=min_site_clusters,
            )
        )
    return folds


def _iecv_freeze_scope_folds(
    *,
    patient_rows: list[dict[str, str]],
    adjudication_rows: list[dict[str, str]],
    min_test_eye_series: int,
    min_site_clusters: int,
) -> list[ValidationFold]:
    scopes = sorted({row["freeze_scope"] for row in patient_rows if row["freeze_scope"]})
    all_patient_ids = {row["patient_id"] for row in patient_rows}
    if len(scopes) <= 1:
        return []
    folds: list[ValidationFold] = []
    for index, scope in enumerate(scopes):
        test_patient_ids = {row["patient_id"] for row in patient_rows if row["freeze_scope"] == scope}
        train_patient_ids = all_patient_ids - test_patient_ids
        folds.append(
            _make_fold(
                fold_id=f"iecv-scope-{index + 1:02d}",
                split_type="leave_one_freeze_scope_out",
                train_scope=";".join(sorted(set(scopes) - {scope})) or "none",
                test_scope=scope,
                patient_rows=patient_rows,
                adjudication_rows=adjudication_rows,
                train_patient_ids=train_patient_ids,
                test_patient_ids=test_patient_ids,
                min_test_eye_series=min_test_eye_series,
                min_site_clusters=min_site_clusters,
            )
        )
    return folds


def build_validation_splits(
    *,
    cohort_freeze_dir: str | Path,
    split_policy: SplitPolicy,
    min_test_eye_series: int,
    min_site_clusters: int,
) -> ValidationSplitOutputs:
    root = Path(cohort_freeze_dir)
    manifest = _load_json(root / "cohort_freeze_manifest.json")
    patient_rows = _patient_rows(root)
    adjudication_rows = _metric_adjudication_rows(root)

    folds: list[ValidationFold] = []
    if split_policy in {"temporal", "both"}:
        folds.extend(
            _temporal_folds(
                patient_rows=patient_rows,
                adjudication_rows=adjudication_rows,
                min_test_eye_series=min_test_eye_series,
                min_site_clusters=min_site_clusters,
            )
        )
    if split_policy in {"iecv", "both"}:
        folds.extend(
            _iecv_site_cluster_folds(
                patient_rows=patient_rows,
                adjudication_rows=adjudication_rows,
                min_test_eye_series=min_test_eye_series,
                min_site_clusters=min_site_clusters,
            )
        )
        folds.extend(
            _iecv_freeze_scope_folds(
                patient_rows=patient_rows,
                adjudication_rows=adjudication_rows,
                min_test_eye_series=min_test_eye_series,
                min_site_clusters=min_site_clusters,
            )
        )

    fold_rows = [fold.to_row() for fold in folds]
    insufficiency_flags = sorted(
        {
            flag
            for fold in folds
            for flag in fold.insufficiency_flags
        }
    )
    split_manifest = {
        "contract_version": "paper2-validation-split-manifest-v1",
        "cohort_freeze_identifier": manifest.get("freeze_label") or manifest.get("freeze_scope") or root.name,
        "split_policy": split_policy,
        "min_test_eye_series": min_test_eye_series,
        "min_site_clusters": min_site_clusters,
        "fold_counts": {
            "total": len(folds),
            "temporal_holdout": sum(1 for fold in folds if fold.split_type == "temporal_holdout"),
            "leave_one_site_cluster_out": sum(1 for fold in folds if fold.split_type == "leave_one_site_cluster_out"),
            "leave_one_freeze_scope_out": sum(1 for fold in folds if fold.split_type == "leave_one_freeze_scope_out"),
        },
        "fold_ids": [fold.fold_id for fold in folds],
        "insufficiency_flags": insufficiency_flags,
        "reproducibility_note": "Folds are emitted deterministically from patient_index.csv and cohort_adjudication_table.csv under the explicit split_policy. No implicit split is executed without this manifest.",
    }
    return ValidationSplitOutputs(
        validation_split_manifest=split_manifest,
        fold_rows=tuple(fold_rows),
        folds=tuple(folds),
    )


def fold_index_fieldnames() -> list[str]:
    return list(_FIELDNAMES)
