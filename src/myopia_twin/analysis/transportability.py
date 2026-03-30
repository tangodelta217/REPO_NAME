from __future__ import annotations

import csv
from dataclasses import dataclass
import json
from math import sqrt
from pathlib import Path
from statistics import fmean, stdev
from typing import Any

from myopia_twin.inference.constrained_fit import fit_constrained_eye
from myopia_twin.io.patient_loader import (
    NormalizedPatientRecord,
    build_constrained_fit_visits,
    normalize_patient_payload,
)
from myopia_twin.io.patient_schema import load_patient_payload
from myopia_twin.io.regime_classifier import classify_patient_regimes
from myopia_twin.paper2.validation_splits import ValidationFold, ValidationSplitOutputs, build_validation_splits
from myopia_twin.report.fit_report import combined_low_confidence_reasons

from myopia_twin.paper2.strata import (
    assign_cycloplegia_stratum,
    assign_device_stratum,
    assign_ortho_k_stratum,
)

_ALLOWED_DEVICE_STRATA = ("same_device", "harmonized_device")
_ALL_DEVICE_STRATA = ("same_device", "harmonized_device", "mixed_unharmonized")
_LOW_CONF_TRACKS = (("operational", (0,)), ("scientific", (12, 24, 36)))
_VALIDATION_FIELDNAMES = [
    "fold_id",
    "split_type",
    "train_scope",
    "test_scope",
    "metric",
    "analysis_track",
    "regime",
    "horizon_months",
    "device_stratum",
    "patient_count_train",
    "patient_count_test",
    "site_cluster_count_train",
    "site_cluster_count_test",
    "evaluable_eye_series_count_train",
    "evaluable_eye_series_count_test",
    "sample_count_test",
    "estimate",
    "ci_lower",
    "ci_upper",
    "cell_exists_in_test_scope",
    "cell_evaluable_in_test_scope",
    "insufficiency_flags",
]
_HETEROGENEITY_FIELDNAMES = [
    "split_type",
    "metric",
    "analysis_track",
    "regime",
    "horizon_months",
    "device_stratum",
    "fold_count",
    "evaluable_fold_count",
    "mean_estimate",
    "min_estimate",
    "max_estimate",
    "heterogeneity_range",
    "insufficiency_flags",
]


@dataclass(frozen=True)
class TransportabilityObservation:
    metric: str
    analysis_track: str
    patient_id: str
    site_cluster_id: str
    eye: str
    regime: str
    horizon_months: int
    device_stratum: str
    value: float


@dataclass(frozen=True)
class CellAvailability:
    metric: str
    analysis_track: str
    patient_id: str
    site_cluster_id: str
    eye: str
    regime: str
    horizon_months: int
    device_stratum: str
    evaluable: bool


@dataclass(frozen=True)
class PatientContext:
    patient_id: str
    site_id: str | None
    site_cluster_id: str
    freeze_scope: str
    record: NormalizedPatientRecord


@dataclass(frozen=True)
class TransportabilityOutputs:
    validation_split_outputs: ValidationSplitOutputs
    temporal_validation_rows: tuple[dict[str, object], ...]
    iecv_validation_rows: tuple[dict[str, object], ...]
    heterogeneity_summary_rows: tuple[dict[str, object], ...]


def _load_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def _load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _cohort_freeze_manifest(cohort_freeze_dir: Path) -> dict[str, Any]:
    return _load_json(cohort_freeze_dir / "cohort_freeze_manifest.json")


def _patient_contexts(cohort_freeze_dir: Path) -> tuple[PatientContext, ...]:
    rows = sorted(_load_csv(cohort_freeze_dir / "patient_index.csv"), key=lambda item: (item["patient_id"], item["bundle_id"]))
    contexts: list[PatientContext] = []
    for row in rows:
        patient_path = Path(row["patient_longitudinal_json"])
        payload = load_patient_payload(patient_path)
        record = normalize_patient_payload(payload, source_path=patient_path)
        contexts.append(
            PatientContext(
                patient_id=record.patient_id,
                site_id=(row["site_id"] or None),
                site_cluster_id=row["site_cluster_id"],
                freeze_scope=row["freeze_scope"],
                record=record,
            )
        )
    return tuple(contexts)


def _subset_record(record: NormalizedPatientRecord, last_visit_index: int) -> NormalizedPatientRecord:
    subset_visits = tuple(visit for visit in record.visits if visit.visit_index <= last_visit_index)
    available_eyes = tuple(
        eye
        for eye in record.available_eyes
        if any(measurement.eye == eye for visit in subset_visits for measurement in visit.eyes)
    )
    return NormalizedPatientRecord(
        patient_id=record.patient_id,
        date_of_birth=record.date_of_birth,
        sex=record.sex,
        ethnicity_bucket=record.ethnicity_bucket,
        parental_myopia_count=record.parental_myopia_count,
        visits=subset_visits,
        available_eyes=available_eyes,
        normalization_flags=record.normalization_flags,
        source_path=record.source_path,
    )


def _full_history_strata(history) -> tuple[str, str, str]:
    return (
        assign_device_stratum(history),
        assign_cycloplegia_stratum(history),
        assign_ortho_k_stratum(history),
    )


def _unlock_eligible(
    *,
    regime: str,
    supported_for_individual_fit: bool,
    device_stratum: str,
    cycloplegia_stratum: str,
    ortho_k_stratum: str,
) -> bool:
    return (
        regime in {"C", "D"}
        and supported_for_individual_fit
        and device_stratum != "mixed_unharmonized"
        and cycloplegia_stratum == "cycloplegic_canonical"
        and ortho_k_stratum != "ortho_k_blocked_from_unlock"
    )


def _forecast_value(fit_result, horizon_months: int) -> tuple[float, float]:
    forecast = getattr(fit_result.forecast_12_24_36m, f"month_{horizon_months}")
    return forecast.axial_length_mm, forecast.spherical_equivalent_D


def _collect_observations(
    contexts: tuple[PatientContext, ...],
) -> tuple[tuple[TransportabilityObservation, ...], tuple[CellAvailability, ...]]:
    observations: list[TransportabilityObservation] = []
    availability: list[CellAvailability] = []

    for context in contexts:
        record = context.record
        full_classification = classify_patient_regimes(record)
        full_classification_by_eye = {item.eye: item for item in full_classification.eyes}

        for eye in record.available_eyes:
            full_history = record.eye_history(eye)
            full_eye_classification = full_classification_by_eye[eye]
            full_device_stratum, _, _ = _full_history_strata(full_history)
            full_fit_result = None
            if full_eye_classification.regime in {"C", "D"} and full_eye_classification.supported_for_individual_fit:
                full_fit_result = fit_constrained_eye(
                    regime=full_eye_classification.regime,
                    visits=build_constrained_fit_visits(record, eye),
                )
            full_low_conf_reasons = combined_low_confidence_reasons(full_eye_classification, full_fit_result)
            availability.append(
                CellAvailability(
                    metric="low_confidence_rate",
                    analysis_track="operational",
                    patient_id=context.patient_id,
                    site_cluster_id=context.site_cluster_id,
                    eye=eye,
                    regime=full_eye_classification.regime,
                    horizon_months=0,
                    device_stratum=full_device_stratum,
                    evaluable=True,
                )
            )
            observations.append(
                TransportabilityObservation(
                    metric="low_confidence_rate",
                    analysis_track="operational",
                    patient_id=context.patient_id,
                    site_cluster_id=context.site_cluster_id,
                    eye=eye,
                    regime=full_eye_classification.regime,
                    horizon_months=0,
                    device_stratum=full_device_stratum,
                    value=1.0 if full_low_conf_reasons else 0.0,
                )
            )

            for training_end_visit_index in range(len(full_history) - 1):
                training_record = _subset_record(record, training_end_visit_index)
                training_classification = classify_patient_regimes(training_record)
                training_eye_classification = next(item for item in training_classification.eyes if item.eye == eye)
                if training_eye_classification.regime not in {"C", "D"} or not training_eye_classification.supported_for_individual_fit:
                    continue

                training_history = training_record.eye_history(eye)
                fit_result = fit_constrained_eye(
                    regime=training_eye_classification.regime,
                    visits=build_constrained_fit_visits(training_record, eye),
                )
                low_conf_reasons = combined_low_confidence_reasons(training_eye_classification, fit_result)
                training_history_full = record.eye_history(eye)

                for outcome_index in range(training_end_visit_index + 1, len(training_history_full)):
                    actual_visit = training_history_full[outcome_index]
                    months_ahead = round((actual_visit.age_years - training_history[-1].age_years) * 12.0)
                    if months_ahead not in {12, 24, 36}:
                        continue

                    window_history = training_history_full[: outcome_index + 1]
                    device_stratum, cycloplegia_stratum, ortho_k_stratum = _full_history_strata(window_history)
                    unlock_eligible = _unlock_eligible(
                        regime=training_eye_classification.regime,
                        supported_for_individual_fit=training_eye_classification.supported_for_individual_fit,
                        device_stratum=device_stratum,
                        cycloplegia_stratum=cycloplegia_stratum,
                        ortho_k_stratum=ortho_k_stratum,
                    )

                    se_available = actual_visit.spherical_equivalent_cycloplegic_D is not None
                    al_available = actual_visit.axial_length_mm is not None
                    for metric_name, metric_available in (
                        ("AL_forecast_MAE_mm", al_available),
                        ("SE_forecast_MAE_D", se_available),
                        ("low_confidence_rate", True),
                    ):
                        availability.append(
                            CellAvailability(
                                metric=metric_name,
                                analysis_track="scientific",
                                patient_id=context.patient_id,
                                site_cluster_id=context.site_cluster_id,
                                eye=eye,
                                regime=training_eye_classification.regime,
                                horizon_months=months_ahead,
                                device_stratum=device_stratum,
                                evaluable=unlock_eligible and metric_available,
                            )
                        )

                    if not unlock_eligible or not al_available:
                        continue
                    predicted_al, predicted_se = _forecast_value(fit_result, months_ahead)
                    observations.append(
                        TransportabilityObservation(
                            metric="AL_forecast_MAE_mm",
                            analysis_track="scientific",
                            patient_id=context.patient_id,
                            site_cluster_id=context.site_cluster_id,
                            eye=eye,
                            regime=training_eye_classification.regime,
                            horizon_months=months_ahead,
                            device_stratum=device_stratum,
                            value=abs(predicted_al - actual_visit.axial_length_mm),
                        )
                    )
                    if se_available:
                        observations.append(
                            TransportabilityObservation(
                                metric="SE_forecast_MAE_D",
                                analysis_track="scientific",
                                patient_id=context.patient_id,
                                site_cluster_id=context.site_cluster_id,
                                eye=eye,
                                regime=training_eye_classification.regime,
                                horizon_months=months_ahead,
                                device_stratum=device_stratum,
                                value=abs(predicted_se - actual_visit.spherical_equivalent_cycloplegic_D),
                            )
                        )
                    observations.append(
                        TransportabilityObservation(
                            metric="low_confidence_rate",
                            analysis_track="scientific",
                            patient_id=context.patient_id,
                            site_cluster_id=context.site_cluster_id,
                            eye=eye,
                            regime=training_eye_classification.regime,
                            horizon_months=months_ahead,
                            device_stratum=device_stratum,
                            value=1.0 if low_conf_reasons else 0.0,
                        )
                    )

    return tuple(observations), tuple(availability)


def _ci(values: list[float]) -> tuple[float | None, float | None]:
    if len(values) < 2:
        return None, None
    current_mean = fmean(values)
    current_stdev = stdev(values)
    radius = 1.96 * (current_stdev / sqrt(len(values)))
    return current_mean - radius, current_mean + radius


def _fold_horizon_empty(
    availability: tuple[CellAvailability, ...],
    *,
    fold: ValidationFold,
    metric: str,
    analysis_track: str,
    regime: str,
    horizon_months: int,
) -> bool:
    if horizon_months == 0:
        return False
    return not any(
        item.patient_id in set(fold.test_patient_ids)
        and item.metric == metric
        and item.analysis_track == analysis_track
        and item.regime == regime
        and item.horizon_months == horizon_months
        for item in availability
    )


def _validation_rows(
    *,
    folds: tuple[ValidationFold, ...],
    availability: tuple[CellAvailability, ...],
    observations: tuple[TransportabilityObservation, ...],
) -> tuple[list[dict[str, object]], list[dict[str, object]]]:
    temporal_rows: list[dict[str, object]] = []
    iecv_rows: list[dict[str, object]] = []

    for fold in folds:
        test_patient_ids = set(fold.test_patient_ids)
        fold_site_clusters = {obs.site_cluster_id for obs in observations if obs.patient_id in test_patient_ids}
        for metric, track, horizons in (
            ("AL_forecast_MAE_mm", "scientific", (12, 24, 36)),
            ("SE_forecast_MAE_D", "scientific", (12, 24, 36)),
            ("low_confidence_rate", "operational", (0,)),
            ("low_confidence_rate", "scientific", (12, 24, 36)),
        ):
            device_strata = _ALL_DEVICE_STRATA if metric == "low_confidence_rate" else _ALL_DEVICE_STRATA
            for regime in ("A", "B", "C", "D"):
                for horizon_months in horizons:
                    horizon_empty = _fold_horizon_empty(
                        availability,
                        fold=fold,
                        metric=metric,
                        analysis_track=track,
                        regime=regime,
                        horizon_months=horizon_months,
                    )
                    for device_stratum in device_strata:
                        if metric in {"AL_forecast_MAE_mm", "SE_forecast_MAE_D"} and device_stratum == "mixed_unharmonized":
                            values: list[float] = []
                            cell_availability = []
                        else:
                            values = [
                                item.value
                                for item in observations
                                if item.patient_id in test_patient_ids
                                and item.metric == metric
                                and item.analysis_track == track
                                and item.regime == regime
                                and item.horizon_months == horizon_months
                                and item.device_stratum == device_stratum
                            ]
                            cell_availability = [
                                item
                                for item in availability
                                if item.patient_id in test_patient_ids
                                and item.metric == metric
                                and item.analysis_track == track
                                and item.regime == regime
                                and item.horizon_months == horizon_months
                                and item.device_stratum == device_stratum
                            ]
                        exists = bool(cell_availability)
                        evaluable = any(item.evaluable for item in cell_availability)
                        flags = list(fold.insufficiency_flags)
                        if metric in {"AL_forecast_MAE_mm", "SE_forecast_MAE_D"} and device_stratum == "mixed_unharmonized":
                            flags.append("mixed_unharmonized_not_fit_dependent_eligible")
                        if horizon_empty:
                            flags.append("empty_horizon")
                        if exists and not evaluable:
                            flags.append("stratum_exists_but_no_evaluable_cells")
                        if not values:
                            flags.append("no_test_data")

                        current_estimate = fmean(values) if values else None
                        ci_lower, ci_upper = _ci(values)
                        row = {
                            "fold_id": fold.fold_id,
                            "split_type": fold.split_type,
                            "train_scope": fold.train_scope,
                            "test_scope": fold.test_scope,
                            "metric": metric,
                            "analysis_track": track,
                            "regime": regime,
                            "horizon_months": horizon_months,
                            "device_stratum": device_stratum,
                            "patient_count_train": fold.patient_count_train,
                            "patient_count_test": fold.patient_count_test,
                            "site_cluster_count_train": fold.site_cluster_count_train,
                            "site_cluster_count_test": fold.site_cluster_count_test,
                            "evaluable_eye_series_count_train": fold.evaluable_eye_series_count_train,
                            "evaluable_eye_series_count_test": fold.evaluable_eye_series_count_test,
                            "sample_count_test": len(values),
                            "estimate": None if current_estimate is None else round(current_estimate, 6),
                            "ci_lower": None if ci_lower is None else round(ci_lower, 6),
                            "ci_upper": None if ci_upper is None else round(ci_upper, 6),
                            "cell_exists_in_test_scope": exists,
                            "cell_evaluable_in_test_scope": evaluable,
                            "insufficiency_flags": ";".join(sorted(set(flags))),
                        }
                        if fold.split_type == "temporal_holdout":
                            temporal_rows.append(row)
                        else:
                            iecv_rows.append(row)
    return temporal_rows, iecv_rows


def _heterogeneity_summary(
    temporal_rows: list[dict[str, object]],
    iecv_rows: list[dict[str, object]],
) -> list[dict[str, object]]:
    grouped: dict[tuple[str, str, str, str, int, str], list[dict[str, object]]] = {}
    for row in temporal_rows + iecv_rows:
        key = (
            str(row["split_type"]),
            str(row["metric"]),
            str(row["analysis_track"]),
            str(row["regime"]),
            int(row["horizon_months"]),
            str(row["device_stratum"]),
        )
        grouped.setdefault(key, []).append(row)

    rows: list[dict[str, object]] = []
    for key in sorted(grouped):
        split_type, metric, track, regime, horizon, device = key
        items = grouped[key]
        estimates = [float(item["estimate"]) for item in items if item["estimate"] is not None]
        flags = sorted(
            {
                flag
                for item in items
                for flag in str(item["insufficiency_flags"]).split(";")
                if flag
            }
        )
        rows.append(
            {
                "split_type": split_type,
                "metric": metric,
                "analysis_track": track,
                "regime": regime,
                "horizon_months": horizon,
                "device_stratum": device,
                "fold_count": len(items),
                "evaluable_fold_count": len(estimates),
                "mean_estimate": None if not estimates else round(fmean(estimates), 6),
                "min_estimate": None if not estimates else round(min(estimates), 6),
                "max_estimate": None if not estimates else round(max(estimates), 6),
                "heterogeneity_range": None if len(estimates) < 2 else round(max(estimates) - min(estimates), 6),
                "insufficiency_flags": ";".join(flags),
            }
        )
    return rows


def run_transportability_analysis(
    *,
    cohort_freeze_dir: str | Path,
    split_policy: str,
    min_test_eye_series: int,
    min_site_clusters: int,
) -> TransportabilityOutputs:
    root = Path(cohort_freeze_dir)
    _cohort_freeze_manifest(root)
    split_outputs = build_validation_splits(
        cohort_freeze_dir=root,
        split_policy=split_policy,  # type: ignore[arg-type]
        min_test_eye_series=min_test_eye_series,
        min_site_clusters=min_site_clusters,
    )
    contexts = _patient_contexts(root)
    observations, availability = _collect_observations(contexts)
    temporal_rows, iecv_rows = _validation_rows(
        folds=split_outputs.folds,
        availability=availability,
        observations=observations,
    )
    heterogeneity_rows = _heterogeneity_summary(temporal_rows, iecv_rows)
    return TransportabilityOutputs(
        validation_split_outputs=split_outputs,
        temporal_validation_rows=tuple(temporal_rows),
        iecv_validation_rows=tuple(iecv_rows),
        heterogeneity_summary_rows=tuple(heterogeneity_rows),
    )


def validation_table_fieldnames() -> list[str]:
    return list(_VALIDATION_FIELDNAMES)


def heterogeneity_fieldnames() -> list[str]:
    return list(_HETEROGENEITY_FIELDNAMES)
