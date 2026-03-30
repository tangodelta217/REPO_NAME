from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
import json
from pathlib import Path
import sys
from typing import Any

from myopia_twin.analysis.bootstrap import (
    BootstrapObservation,
    BootstrapSettings,
    bootstrap_metric_summaries,
)
from myopia_twin.analysis.prediction_profiles import profile_al_prediction_horizons
from myopia_twin.analysis.profile_likelihood import (
    ProfileSearchSettings,
    profile_supported_parameters,
)
from myopia_twin.inference.constrained_fit import fit_constrained_eye
from myopia_twin.io.patient_loader import (
    NormalizedPatientRecord,
    build_constrained_fit_visits,
    normalize_patient_payload,
)
from myopia_twin.io.patient_schema import load_patient_payload
from myopia_twin.io.regime_classifier import classify_patient_regimes
from myopia_twin.paper2.artifact_provenance import (
    file_sha256,
    make_input_artifact,
    make_upstream_manifest,
    write_artifact_bundle_provenance,
)
from myopia_twin.paper2.clusters import freeze_scope_cluster_id
from myopia_twin.paper2.strata import (
    assign_cycloplegia_stratum,
    assign_device_stratum,
    assign_ortho_k_stratum,
)
from myopia_twin.report.fit_report import combined_low_confidence_reasons

_DEVICE_STRATA = ("same_device", "harmonized_device", "mixed_unharmonized")
_CYCLOPLEGIA_STRATA = ("cycloplegic_canonical", "noncanonical")
_ORTHO_K_STRATA = (
    "no_current_or_recent_ortho_k",
    "current_or_recent_ortho_k_with_complete_washout_and_no_contamination",
    "ortho_k_blocked_from_unlock",
)
_AL_SE_FIELDNAMES = [
    "metric",
    "analysis_track",
    "regime",
    "horizon_months",
    "device_stratum",
    "cycloplegia_stratum",
    "ortho_k_stratum",
    "sample_count",
    "mean_absolute_error",
    "bootstrap_mean_absolute_error",
    "bootstrap_min_absolute_error",
    "bootstrap_max_absolute_error",
]
_LOW_CONF_FIELDNAMES = [
    "analysis_track",
    "regime",
    "horizon_months",
    "device_stratum",
    "cycloplegia_stratum",
    "ortho_k_stratum",
    "sample_count",
    "low_confidence_count",
    "low_confidence_rate",
    "bootstrap_mean_rate",
    "bootstrap_min_rate",
    "bootstrap_max_rate",
]
_IDENTIFIABILITY_FIELDNAMES = [
    "site_id",
    "site_cluster_id",
    "patient_id",
    "eye",
    "regime",
    "training_end_visit_index",
    "analysis_object",
    "name",
    "horizon_months",
    "device_stratum",
    "cycloplegia_stratum",
    "ortho_k_stratum",
    "classification",
    "best_value",
    "lower_gap_ratio",
    "upper_gap_ratio",
    "low_confidence_reasons",
    "identifiability_warnings",
]


@dataclass(frozen=True)
class FreezePatientContext:
    patient_id: str
    site_id: str | None
    site_cluster_id: str
    freeze_scope: str
    patient_path: Path
    record: NormalizedPatientRecord


def _write_json(path: Path, payload: dict[str, object]) -> None:
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")


def _write_csv(path: Path, rows: list[dict[str, object]], fieldnames: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def _load_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def _round_float(value: float | None) -> float | None:
    if value is None:
        return None
    return round(value, 6)


def _freeze_manifest_path(freeze_dir: Path) -> Path:
    cohort_manifest = freeze_dir / "cohort_freeze_manifest.json"
    if cohort_manifest.exists():
        return cohort_manifest
    return freeze_dir / "freeze_manifest.json"


def _single_patient_context(freeze_manifest: dict[str, Any], freeze_dir: Path) -> tuple[FreezePatientContext, ...]:
    patient_path = Path(freeze_manifest["input_files"]["patient_longitudinal_json"])
    patient_payload = load_patient_payload(patient_path)
    record = normalize_patient_payload(patient_payload, source_path=patient_path)
    freeze_scope = str(freeze_manifest.get("freeze_scope") or freeze_manifest.get("freeze_label") or freeze_dir.name)
    return (
        FreezePatientContext(
            patient_id=record.patient_id,
            site_id=None,
            site_cluster_id=freeze_scope_cluster_id(freeze_scope),
            freeze_scope=freeze_scope,
            patient_path=patient_path,
            record=record,
        ),
    )


def _cohort_patient_contexts(freeze_manifest: dict[str, Any], freeze_dir: Path) -> tuple[FreezePatientContext, ...]:
    patient_index_path = freeze_dir / "patient_index.csv"
    rows = sorted(_load_csv(patient_index_path), key=lambda item: (item["patient_id"], item["bundle_id"]))
    contexts: list[FreezePatientContext] = []
    for row in rows:
        patient_path = Path(row["patient_longitudinal_json"])
        patient_payload = load_patient_payload(patient_path)
        record = normalize_patient_payload(patient_payload, source_path=patient_path)
        contexts.append(
            FreezePatientContext(
                patient_id=record.patient_id,
                site_id=(row["site_id"] or None),
                site_cluster_id=row["site_cluster_id"] or freeze_scope_cluster_id(row["freeze_scope"]),
                freeze_scope=row["freeze_scope"],
                patient_path=patient_path,
                record=record,
            )
        )
    return tuple(contexts)


def _load_freeze_inputs(freeze_dir: Path) -> tuple[dict[str, Any], tuple[FreezePatientContext, ...]]:
    freeze_manifest_path = _freeze_manifest_path(freeze_dir)
    freeze_manifest = json.loads(freeze_manifest_path.read_text(encoding="utf-8"))
    contract_version = str(freeze_manifest.get("contract_version", ""))
    if contract_version == "paper2-cohort-freeze-v1":
        return freeze_manifest, _cohort_patient_contexts(freeze_manifest, freeze_dir)
    return freeze_manifest, _single_patient_context(freeze_manifest, freeze_dir)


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


def _bootstrap_lookup(
    summaries,
) -> dict[tuple[str, str, str, int, str, str, str], dict[str, float | int | None]]:
    return {
        (
            summary.metric,
            summary.analysis_track,
            summary.regime,
            summary.horizon_months,
            summary.device_stratum,
            summary.cycloplegia_stratum,
            summary.ortho_k_stratum,
        ): {
            "bootstrap_mean": summary.bootstrap_mean,
            "bootstrap_min": summary.bootstrap_min,
            "bootstrap_max": summary.bootstrap_max,
            "sample_count": summary.sample_count,
            "observed_mean": summary.observed_mean,
        }
        for summary in summaries
    }


def _metric_grid_rows(
    *,
    metric: str,
    observations: tuple[BootstrapObservation, ...],
    bootstrap_map: dict[tuple[str, str, str, int, str, str, str], dict[str, float | int | None]],
) -> list[dict[str, object]]:
    observed_grouped: dict[tuple[str, int, str, str, str], list[float]] = {}
    for observation in observations:
        key = (
            observation.regime,
            observation.horizon_months,
            observation.device_stratum,
            observation.cycloplegia_stratum,
            observation.ortho_k_stratum,
        )
        observed_grouped.setdefault(key, []).append(observation.value)

    rows: list[dict[str, object]] = []
    for regime in ("A", "B", "C", "D"):
        for horizon_months in (12, 24, 36):
            for device_stratum in _DEVICE_STRATA:
                for cycloplegia_stratum in _CYCLOPLEGIA_STRATA:
                    for ortho_k_stratum in _ORTHO_K_STRATA:
                        grouped_key = (
                            regime,
                            horizon_months,
                            device_stratum,
                            cycloplegia_stratum,
                            ortho_k_stratum,
                        )
                        bootstrap_key = (
                            metric,
                            "scientific",
                            regime,
                            horizon_months,
                            device_stratum,
                            cycloplegia_stratum,
                            ortho_k_stratum,
                        )
                        values = observed_grouped.get(grouped_key, [])
                        bootstrap = bootstrap_map.get(bootstrap_key, {})
                        rows.append(
                            {
                                "metric": metric,
                                "analysis_track": "scientific",
                                "regime": regime,
                                "horizon_months": horizon_months,
                                "device_stratum": device_stratum,
                                "cycloplegia_stratum": cycloplegia_stratum,
                                "ortho_k_stratum": ortho_k_stratum,
                                "sample_count": len(values),
                                "mean_absolute_error": (_round_float(sum(values) / len(values)) if values else None),
                                "bootstrap_mean_absolute_error": _round_float(bootstrap.get("bootstrap_mean")),
                                "bootstrap_min_absolute_error": _round_float(bootstrap.get("bootstrap_min")),
                                "bootstrap_max_absolute_error": _round_float(bootstrap.get("bootstrap_max")),
                            }
                        )
    return rows


def _low_confidence_rows(
    *,
    operational_observations: tuple[BootstrapObservation, ...],
    scientific_observations: tuple[BootstrapObservation, ...],
    bootstrap_map: dict[tuple[str, str, str, int, str, str, str], dict[str, float | int | None]],
) -> list[dict[str, object]]:
    grouped: dict[tuple[str, str, int, str, str, str], list[float]] = {}
    for observation in operational_observations + scientific_observations:
        key = (
            observation.analysis_track,
            observation.regime,
            observation.horizon_months,
            observation.device_stratum,
            observation.cycloplegia_stratum,
            observation.ortho_k_stratum,
        )
        grouped.setdefault(key, []).append(observation.value)

    rows: list[dict[str, object]] = []
    for analysis_track, horizons in (("operational", (0,)), ("scientific", (12, 24, 36))):
        for regime in ("A", "B", "C", "D"):
            for horizon_months in horizons:
                for device_stratum in _DEVICE_STRATA:
                    for cycloplegia_stratum in _CYCLOPLEGIA_STRATA:
                        for ortho_k_stratum in _ORTHO_K_STRATA:
                            key = (
                                analysis_track,
                                regime,
                                horizon_months,
                                device_stratum,
                                cycloplegia_stratum,
                                ortho_k_stratum,
                            )
                            bootstrap_key = (
                                "low_confidence_rate",
                                analysis_track,
                                regime,
                                horizon_months,
                                device_stratum,
                                cycloplegia_stratum,
                                ortho_k_stratum,
                            )
                            values = grouped.get(key, [])
                            low_confidence_count = sum(1 for item in values if item > 0.5)
                            rate = (low_confidence_count / len(values)) if values else None
                            bootstrap = bootstrap_map.get(bootstrap_key, {})
                            rows.append(
                                {
                                    "analysis_track": analysis_track,
                                    "regime": regime,
                                    "horizon_months": horizon_months,
                                    "device_stratum": device_stratum,
                                    "cycloplegia_stratum": cycloplegia_stratum,
                                    "ortho_k_stratum": ortho_k_stratum,
                                    "sample_count": len(values),
                                    "low_confidence_count": low_confidence_count,
                                    "low_confidence_rate": _round_float(rate),
                                    "bootstrap_mean_rate": _round_float(bootstrap.get("bootstrap_mean")),
                                    "bootstrap_min_rate": _round_float(bootstrap.get("bootstrap_min")),
                                    "bootstrap_max_rate": _round_float(bootstrap.get("bootstrap_max")),
                                }
                            )
    return rows


def _forecast_value(fit_result, horizon_months: int) -> tuple[float, float]:
    forecast = getattr(fit_result.forecast_12_24_36m, f"month_{horizon_months}")
    return forecast.axial_length_mm, forecast.spherical_equivalent_D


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


def _site_cluster_warnings(
    *,
    resampling_unit: str,
    patient_contexts: tuple[FreezePatientContext, ...],
) -> list[str]:
    if resampling_unit != "site_cluster":
        return []
    cluster_ids = sorted({item.site_cluster_id for item in patient_contexts})
    if len(cluster_ids) < 2:
        return [f"insufficient_site_clusters_for_stable_interpretation:{len(cluster_ids)}"]
    return []


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Run bootstrap and profile-likelihood analyses from a Paper 2 freeze or cohort-freeze folder.",
    )
    parser.add_argument("freeze_dir", help="Path to a freeze directory created by build_paper2_freeze or build_paper2_cohort_freeze.")
    parser.add_argument("--output-dir", help="Directory where analysis outputs are written. Defaults to <freeze_dir>/analysis.")
    parser.add_argument("--seed", type=int, default=0, help="Bootstrap random seed.")
    parser.add_argument("--bootstrap-replicates", type=int, default=128, help="Bootstrap replicates.")
    parser.add_argument(
        "--resampling-unit",
        choices=("eye_series", "patient", "site_cluster"),
        default="eye_series",
        help="Bootstrap resampling unit. Strata remain preserved under the selected resampling unit.",
    )
    parser.add_argument(
        "--beta-c-library",
        default="class_agnostic_default",
        choices=("class_agnostic_default", "weak_ranked_structural", "no_environment_effect"),
        help="Frozen beta_C sensitivity library used by the fitter.",
    )
    parser.add_argument("--sigma-axial-length-mm", type=float, default=0.05, help="AL observation scale [mm].")
    parser.add_argument("--sigma-spherical-equivalent-D", type=float, default=0.50, help="SE observation scale [D].")
    parser.add_argument("--coarse-grid-points", type=int, default=9, help="Coarse deterministic grid resolution.")
    parser.add_argument("--refine-grid-points", type=int, default=7, help="Refined deterministic grid resolution.")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    argv_items = list(argv) if argv is not None else sys.argv[1:]
    freeze_dir = Path(args.freeze_dir)
    output_dir = Path(args.output_dir) if args.output_dir else (freeze_dir / "analysis")
    output_dir.mkdir(parents=True, exist_ok=True)

    freeze_manifest, patient_contexts = _load_freeze_inputs(freeze_dir)
    global_flags = freeze_manifest.get("global_flags", {})
    if global_flags.get("phi_contamination_detected"):
        raise ValueError("cannot run Paper 2 analysis on a freeze with phi_contamination_detected")
    if global_flags.get("chronology_failure_detected"):
        raise ValueError("cannot run Paper 2 analysis on a freeze with chronology_failure_detected")
    if global_flags.get("adjudication_complete") is False:
        raise ValueError("cannot run Paper 2 analysis on a freeze with adjudication_complete=false")

    bootstrap_settings = BootstrapSettings(
        random_seed=args.seed,
        replicates=args.bootstrap_replicates,
        resampling_unit=args.resampling_unit,
    )
    profile_settings = ProfileSearchSettings(
        beta_c_library_key=args.beta_c_library,
        sigma_axial_length_mm=args.sigma_axial_length_mm,
        sigma_spherical_equivalent_D=args.sigma_spherical_equivalent_D,
        coarse_grid_points=args.coarse_grid_points,
        refine_grid_points=args.refine_grid_points,
    )

    al_observations: list[BootstrapObservation] = []
    se_observations: list[BootstrapObservation] = []
    operational_low_conf_observations: list[BootstrapObservation] = []
    scientific_low_conf_observations: list[BootstrapObservation] = []
    identifiability_rows: list[dict[str, object]] = []

    for context in patient_contexts:
        record = context.record
        full_classification = classify_patient_regimes(record)
        full_classification_by_eye = {item.eye: item for item in full_classification.eyes}

        for eye in record.available_eyes:
            full_history = record.eye_history(eye)
            full_eye_classification = full_classification_by_eye[eye]
            full_device_stratum, full_cycloplegia_stratum, full_ortho_k_stratum = _full_history_strata(full_history)
            full_fit_result = None
            if full_eye_classification.regime in {"C", "D"} and full_eye_classification.supported_for_individual_fit:
                full_fit_result = fit_constrained_eye(
                    regime=full_eye_classification.regime,
                    visits=build_constrained_fit_visits(record, eye),
                    beta_c_library_key=args.beta_c_library,
                    sigma_axial_length_mm=args.sigma_axial_length_mm,
                    sigma_spherical_equivalent_D=args.sigma_spherical_equivalent_D,
                    coarse_grid_points=args.coarse_grid_points,
                    refine_grid_points=args.refine_grid_points,
                )

            full_low_conf_reasons = combined_low_confidence_reasons(full_eye_classification, full_fit_result)
            operational_low_conf_observations.append(
                BootstrapObservation(
                    metric="low_confidence_rate",
                    analysis_track="operational",
                    patient_id=context.patient_id,
                    eye=eye,
                    regime=full_eye_classification.regime,
                    horizon_months=0,
                    device_stratum=full_device_stratum,
                    cycloplegia_stratum=full_cycloplegia_stratum,
                    ortho_k_stratum=full_ortho_k_stratum,
                    value=1.0 if full_low_conf_reasons else 0.0,
                    site_cluster_id=context.site_cluster_id,
                )
            )

            profile_cache: dict[int, tuple[tuple[dict[str, object], ...], tuple[dict[str, object], ...], tuple[str, ...], tuple[str, ...]]] = {}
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
                    beta_c_library_key=args.beta_c_library,
                    sigma_axial_length_mm=args.sigma_axial_length_mm,
                    sigma_spherical_equivalent_D=args.sigma_spherical_equivalent_D,
                    coarse_grid_points=args.coarse_grid_points,
                    refine_grid_points=args.refine_grid_points,
                )
                low_conf_reasons = combined_low_confidence_reasons(training_eye_classification, fit_result)
                identifiability_warnings = tuple(fit_result.identifiability_warnings)
                if training_end_visit_index not in profile_cache:
                    parameter_profiles = profile_supported_parameters(
                        regime=training_eye_classification.regime,
                        visits=build_constrained_fit_visits(training_record, eye),
                        settings=profile_settings,
                    )
                    prediction_profiles = profile_al_prediction_horizons(
                        regime=training_eye_classification.regime,
                        visits=build_constrained_fit_visits(training_record, eye),
                        settings=profile_settings,
                    )
                    profile_cache[training_end_visit_index] = (
                        tuple(profile.to_row() for profile in parameter_profiles),
                        tuple(profile.to_row() for profile in prediction_profiles),
                        low_conf_reasons,
                        identifiability_warnings,
                    )
                parameter_profile_rows, prediction_profile_rows, cached_low_conf_reasons, cached_warnings = profile_cache[training_end_visit_index]
                train_device_stratum, train_cycloplegia_stratum, train_ortho_k_stratum = _full_history_strata(training_history)
                for row in parameter_profile_rows:
                    identifiability_rows.append(
                        {
                            "site_id": context.site_id or "",
                            "site_cluster_id": context.site_cluster_id,
                            "patient_id": context.patient_id,
                            "eye": eye,
                            "regime": training_eye_classification.regime,
                            "training_end_visit_index": training_end_visit_index,
                            "analysis_object": "parameter_profile",
                            "name": row["parameter_name"],
                            "horizon_months": 0,
                            "device_stratum": train_device_stratum,
                            "cycloplegia_stratum": train_cycloplegia_stratum,
                            "ortho_k_stratum": train_ortho_k_stratum,
                            "classification": row["classification"],
                            "best_value": row["best_value"],
                            "lower_gap_ratio": row["lower_gap_ratio"],
                            "upper_gap_ratio": row["upper_gap_ratio"],
                            "low_confidence_reasons": ";".join(cached_low_conf_reasons),
                            "identifiability_warnings": ";".join(cached_warnings),
                        }
                    )
                for row in prediction_profile_rows:
                    identifiability_rows.append(
                        {
                            "site_id": context.site_id or "",
                            "site_cluster_id": context.site_cluster_id,
                            "patient_id": context.patient_id,
                            "eye": eye,
                            "regime": training_eye_classification.regime,
                            "training_end_visit_index": training_end_visit_index,
                            "analysis_object": "prediction_profile",
                            "name": "AL_forecast",
                            "horizon_months": row["horizon_months"],
                            "device_stratum": train_device_stratum,
                            "cycloplegia_stratum": train_cycloplegia_stratum,
                            "ortho_k_stratum": train_ortho_k_stratum,
                            "classification": row["classification"],
                            "best_value": row["best_prediction_axial_length_mm"],
                            "lower_gap_ratio": row["lower_gap_ratio"],
                            "upper_gap_ratio": row["upper_gap_ratio"],
                            "low_confidence_reasons": ";".join(cached_low_conf_reasons),
                            "identifiability_warnings": ";".join(cached_warnings),
                        }
                    )

                training_history_full = record.eye_history(eye)
                for outcome_index in range(training_end_visit_index + 1, len(training_history_full)):
                    actual_visit = training_history_full[outcome_index]
                    months_ahead = round((actual_visit.age_years - training_history[-1].age_years) * 12.0)
                    if months_ahead not in {12, 24, 36}:
                        continue
                    window_history = training_history_full[: outcome_index + 1]
                    device_stratum, cycloplegia_stratum, ortho_k_stratum = _full_history_strata(window_history)
                    if not _unlock_eligible(
                        regime=training_eye_classification.regime,
                        supported_for_individual_fit=training_eye_classification.supported_for_individual_fit,
                        device_stratum=device_stratum,
                        cycloplegia_stratum=cycloplegia_stratum,
                        ortho_k_stratum=ortho_k_stratum,
                    ):
                        continue
                    if actual_visit.axial_length_mm is None:
                        continue

                    predicted_al, predicted_se = _forecast_value(fit_result, months_ahead)
                    al_observations.append(
                        BootstrapObservation(
                            metric="AL_forecast_MAE_mm",
                            analysis_track="scientific",
                            patient_id=context.patient_id,
                            eye=eye,
                            regime=training_eye_classification.regime,
                            horizon_months=months_ahead,
                            device_stratum=device_stratum,
                            cycloplegia_stratum=cycloplegia_stratum,
                            ortho_k_stratum=ortho_k_stratum,
                            value=abs(predicted_al - actual_visit.axial_length_mm),
                            site_cluster_id=context.site_cluster_id,
                        )
                    )
                    se_observations.append(
                        BootstrapObservation(
                            metric="SE_forecast_MAE_D",
                            analysis_track="scientific",
                            patient_id=context.patient_id,
                            eye=eye,
                            regime=training_eye_classification.regime,
                            horizon_months=months_ahead,
                            device_stratum=device_stratum,
                            cycloplegia_stratum=cycloplegia_stratum,
                            ortho_k_stratum=ortho_k_stratum,
                            value=abs(predicted_se - actual_visit.spherical_equivalent_cycloplegic_D),
                            site_cluster_id=context.site_cluster_id,
                        )
                    )
                    scientific_low_conf_observations.append(
                        BootstrapObservation(
                            metric="low_confidence_rate",
                            analysis_track="scientific",
                            patient_id=context.patient_id,
                            eye=eye,
                            regime=training_eye_classification.regime,
                            horizon_months=months_ahead,
                            device_stratum=device_stratum,
                            cycloplegia_stratum=cycloplegia_stratum,
                            ortho_k_stratum=ortho_k_stratum,
                            value=1.0 if low_conf_reasons else 0.0,
                            site_cluster_id=context.site_cluster_id,
                        )
                    )

    bootstrap_summaries = bootstrap_metric_summaries(
        tuple(al_observations + se_observations + operational_low_conf_observations + scientific_low_conf_observations),
        settings=bootstrap_settings,
    )
    bootstrap_map = _bootstrap_lookup(bootstrap_summaries)
    al_rows = _metric_grid_rows(
        metric="AL_forecast_MAE_mm",
        observations=tuple(al_observations),
        bootstrap_map=bootstrap_map,
    )
    se_rows = _metric_grid_rows(
        metric="SE_forecast_MAE_D",
        observations=tuple(se_observations),
        bootstrap_map=bootstrap_map,
    )
    low_conf_rows = _low_confidence_rows(
        operational_observations=tuple(operational_low_conf_observations),
        scientific_observations=tuple(scientific_low_conf_observations),
        bootstrap_map=bootstrap_map,
    )

    interpretation_warnings = _site_cluster_warnings(
        resampling_unit=args.resampling_unit,
        patient_contexts=patient_contexts,
    )
    for warning in interpretation_warnings:
        print(f"warning: {warning}", file=sys.stderr)

    bootstrap_manifest = {
        "contract_version": "paper2-bootstrap-settings-v1",
        "freeze_label": freeze_manifest.get("freeze_label"),
        "freeze_dir": str(freeze_dir),
        "metrics": [
            "AL_forecast_MAE_mm",
            "SE_forecast_MAE_D",
            "low_confidence_rate",
        ],
        "settings": bootstrap_settings.to_json_dict(),
        "cohort_summary": {
            "patient_count": len(patient_contexts),
            "site_cluster_count": len({item.site_cluster_id for item in patient_contexts}),
            "freeze_contract_version": freeze_manifest.get("contract_version"),
        },
        "interpretation_warnings": interpretation_warnings,
    }
    profile_manifest = {
        "contract_version": "paper2-profile-likelihood-settings-v1",
        "freeze_label": freeze_manifest.get("freeze_label"),
        "freeze_dir": str(freeze_dir),
        "profile_types": [
            "parameter_profile_likelihood",
            "prediction_profile_likelihood_AL_12_24_36m",
        ],
        "settings": profile_settings.to_json_dict(),
        "verdict_note": "No Fisher information matrix verdict is emitted. Classifications are derived from deterministic profile gap behavior on the current runtime grid.",
    }

    _write_json(output_dir / "bootstrap_settings_manifest.json", bootstrap_manifest)
    _write_json(output_dir / "profile_likelihood_settings_manifest.json", profile_manifest)
    _write_csv(output_dir / "al_forecast_metrics.csv", al_rows, _AL_SE_FIELDNAMES)
    _write_csv(output_dir / "se_forecast_metrics.csv", se_rows, _AL_SE_FIELDNAMES)
    _write_csv(output_dir / "low_confidence_summary.csv", low_conf_rows, _LOW_CONF_FIELDNAMES)
    _write_csv(output_dir / "identifiability_summary.csv", identifiability_rows, _IDENTIFIABILITY_FIELDNAMES)
    freeze_manifest_path = _freeze_manifest_path(freeze_dir)
    input_artifacts = [
        make_input_artifact(
            artifact_kind="freeze_manifest",
            role="analysis_freeze_manifest",
            required=True,
            logical_id=freeze_manifest_path.name,
            sha256_hex=file_sha256(freeze_manifest_path),
        )
    ]
    patient_index_path = freeze_dir / "patient_index.csv"
    if patient_index_path.exists():
        input_artifacts.append(
            make_input_artifact(
                artifact_kind="patient_index",
                role="cohort_patient_index",
                required=False,
                logical_id=patient_index_path.name,
                sha256_hex=file_sha256(patient_index_path),
            )
        )
    cluster_manifest_path = freeze_dir / "cluster_manifest.csv"
    if cluster_manifest_path.exists():
        input_artifacts.append(
            make_input_artifact(
                artifact_kind="cluster_manifest",
                role="cohort_cluster_manifest",
                required=False,
                logical_id=cluster_manifest_path.name,
                sha256_hex=file_sha256(cluster_manifest_path),
            )
        )
    provenance_path = write_artifact_bundle_provenance(
        bundle_kind="paper2_analysis_bundle",
        producer_id="myopia_twin.cli.run_paper2_analysis",
        entrypoint="python -m myopia_twin.cli.run_paper2_analysis",
        argv=argv_items,
        output_root=output_dir,
        parameter_payload={
            "beta_c_library": args.beta_c_library,
            "bootstrap_replicates": args.bootstrap_replicates,
            "coarse_grid_points": args.coarse_grid_points,
            "freeze_identifier": str(freeze_manifest.get("freeze_label") or freeze_dir.name),
            "refine_grid_points": args.refine_grid_points,
            "resampling_unit": args.resampling_unit,
            "seed": args.seed,
            "sigma_axial_length_mm": args.sigma_axial_length_mm,
            "sigma_spherical_equivalent_D": args.sigma_spherical_equivalent_D,
        },
        input_artifacts=input_artifacts,
        output_artifact_specs=[
            ("bootstrap_settings_manifest", "bootstrap_settings_manifest.json"),
            ("profile_likelihood_settings_manifest", "profile_likelihood_settings_manifest.json"),
            ("al_forecast_metrics", "al_forecast_metrics.csv"),
            ("se_forecast_metrics", "se_forecast_metrics.csv"),
            ("low_confidence_summary", "low_confidence_summary.csv"),
            ("identifiability_summary", "identifiability_summary.csv"),
        ],
        upstream_manifests=[
            make_upstream_manifest(
                artifact_kind="freeze_manifest",
                logical_id=str(freeze_manifest.get("freeze_label") or freeze_dir.name),
                contract_version=str(freeze_manifest.get("contract_version") or ""),
                relative_path=freeze_manifest_path.name,
            )
        ],
        source_root=Path.cwd(),
    )

    for name in (
        "bootstrap_settings_manifest.json",
        "profile_likelihood_settings_manifest.json",
        "al_forecast_metrics.csv",
        "se_forecast_metrics.csv",
        "low_confidence_summary.csv",
        "identifiability_summary.csv",
        provenance_path.name,
    ):
        print(f"wrote {output_dir / name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
