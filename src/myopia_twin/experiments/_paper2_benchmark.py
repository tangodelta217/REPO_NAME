from __future__ import annotations

from calendar import monthrange
from csv import DictWriter
from dataclasses import dataclass, replace
from datetime import date, timedelta
import json
from pathlib import Path
from statistics import fmean
from typing import Any, Iterable, Literal, Sequence

from myopia_twin.analysis.robust_ranking import run_robust_counterfactual_ranking
from myopia_twin.domain.types import EyeLabel
from myopia_twin.experiments.counterfactual import pairwise_ranking_agreement, run_counterfactual_scenarios
from myopia_twin.inference.set_valued import SetValuedFitResult, fit_admissible_set
from myopia_twin.io.patient_loader import (
    NormalizedPatientRecord,
    build_provenance_aware_constrained_fit_visits,
    normalize_patient_payload,
)
from myopia_twin.io.patient_schema import assert_patient_payload_valid
from myopia_twin.io.regime_classifier import EyeRegimeClassification, classify_patient_regimes
from myopia_twin.model.minimal import ChildParameterBox
from myopia_twin.observation import (
    ObservationDeviceMetadata,
    ObservationOperator,
    ObservationOperatorResult,
    ObservationProvenance,
    ObservationSessionMetadata,
)
from myopia_twin.synthetic.cohort_builder import (
    SyntheticDataset,
    SyntheticEyeDataset,
    SyntheticObservedVisitRecord,
    SyntheticPatientDataset,
    build_synthetic_dataset,
)
from myopia_twin.synthetic.priors import SyntheticDatasetConfig

DeviceMode = Literal["same_device", "mixed_harmonized", "mixed_unharmonized"]
CycloplegiaMode = Literal["cycloplegic", "noncycloplegic"]
OrthoKMode = Literal["truthful", "contaminated", "clean", "misspecified_native"]
AdherenceMode = Literal["known", "noisy", "unknown", "not_recorded"]
MetadataMode = Literal["truthful", "stable_mask"]
EvaluationStatus = Literal["evaluable", "gray_zone", "abstain"]

SUPPORTED_REGIMES: tuple[str, ...] = ("A", "B", "C", "D")
VISIT_COUNTS: tuple[int, ...] = (1, 2, 3, 4)
DEVICE_MODES: tuple[DeviceMode, ...] = ("same_device", "mixed_harmonized", "mixed_unharmonized")
CYCLOPLEGIA_MODES: tuple[CycloplegiaMode, ...] = ("cycloplegic", "noncycloplegic")
ORTHO_K_MATRIX_MODES: tuple[str, ...] = ("clean", "contaminated")
ADHERENCE_MODES: tuple[AdherenceMode, ...] = ("known", "noisy", "unknown")

_STATUS_ORDER = {"supported": 0, "low_confidence": 1, "blocked": 2}


def _add_months(value: date, months: int) -> date:
    year = value.year + (value.month - 1 + months) // 12
    month = (value.month - 1 + months) % 12 + 1
    day = min(value.day, monthrange(year, month)[1])
    return date(year, month, day)


def _baseline_date() -> date:
    return date(2024, 1, 15)


def _dob_from_baseline(*, baseline_date: date, baseline_age_years: float) -> str:
    days = int(round(baseline_age_years * 365.2425))
    return (baseline_date - timedelta(days=days)).isoformat()


def _round_float(value: float | None) -> float | None:
    if value is None:
        return None
    return round(value, 6)


def _adherence_band(value: float) -> str:
    if value <= 0.49:
        return "low"
    if value <= 0.84:
        return "medium"
    return "high"


def _noisy_adherence_band(value: float) -> str:
    truthful = _adherence_band(value)
    if truthful == "high":
        return "medium"
    if truthful == "medium":
        return "low"
    return "medium"


def _treatment_pattern_for_scenario(scenario_name: str) -> str:
    if scenario_name in {
        "switch_atropine_to_soft_cl",
        "ortho_k_recent_washout",
        "stabilized_post_ortho_k",
        "cessation_stress_test",
    }:
        return "switch"
    return "stable"


def _bool_text(value: bool) -> str:
    return "true" if value else "false"


def _mean(values: Iterable[float | None]) -> float | None:
    numbers = [value for value in values if value is not None]
    if not numbers:
        return None
    return round(fmean(numbers), 6)


def _width_total(set_fit: SetValuedFitResult) -> float:
    width = set_fit.admissible_theta.mu0_mm_per_month.width
    if set_fit.admissible_theta.q_eff_per_month is not None:
        width += set_fit.admissible_theta.q_eff_per_month.width
    if set_fit.admissible_theta.response_gain_mm_per_month is not None:
        width += set_fit.admissible_theta.response_gain_mm_per_month.width
    return width


def supported_parameter_recovery_error(
    *,
    box: ChildParameterBox,
    truth_mu0_mm_per_month: float,
    truth_q_eff_per_month: float,
    truth_response_gain_mm_per_month: float,
    estimated_mu0_mm_per_month: float,
    estimated_q_eff_per_month: float,
    estimated_response_gain_mm_per_month: float,
    q_eff_supported: bool,
    xi_supported: bool,
) -> float:
    spans = {
        "mu0": max(box.mu0_max_mm_per_month - box.mu0_min_mm_per_month, 1e-12),
        "q_eff": max(box.q_eff_max_per_month - box.q_eff_min_per_month, 1e-12),
        "xi": max(box.response_gain_max_mm_per_month - box.response_gain_min_mm_per_month, 1e-12),
    }
    errors = [
        abs(estimated_mu0_mm_per_month - truth_mu0_mm_per_month) / spans["mu0"],
    ]
    if q_eff_supported:
        errors.append(abs(estimated_q_eff_per_month - truth_q_eff_per_month) / spans["q_eff"])
    if xi_supported:
        errors.append(abs(estimated_response_gain_mm_per_month - truth_response_gain_mm_per_month) / spans["xi"])
    return round(fmean(errors), 6)


def benchmark_dataset_config(seed: int = 2026) -> SyntheticDatasetConfig:
    return SyntheticDatasetConfig(
        profile_name="benchmark",
        cohort_size=10,
        seed=seed,
        same_device_rate=1.0,
        mixed_device_rate=0.0,
        mixed_unharmonized_rate=0.0,
        noncanonical_refraction_rate=0.0,
        software_change_rate=0.0,
        partial_cycloplegia_rate=0.0,
        forced_regime_sequence=("A", "A", "B", "B", "C", "C", "C", "D", "D", "D"),
        forced_scenarios=(
            "observation_only",
            "stable_spectacles",
            "stable_soft_cl",
            "ortho_k_recent_washout",
            "observation_only",
            "switch_atropine_to_soft_cl",
            "stabilized_post_ortho_k",
            "stable_atropine",
            "stable_ortho_k",
            "cessation_stress_test",
        ),
    )


def build_paper2_benchmark_dataset(seed: int = 2026) -> SyntheticDataset:
    return build_synthetic_dataset(benchmark_dataset_config(seed=seed))


def select_patients_by_regime(dataset: SyntheticDataset) -> dict[str, list[SyntheticPatientDataset]]:
    grouped: dict[str, list[SyntheticPatientDataset]] = {regime: [] for regime in SUPPORTED_REGIMES}
    for patient in dataset.patients:
        grouped[patient.regime].append(patient)
    return grouped


def benchmark_patients(
    dataset: SyntheticDataset,
    *,
    regimes: Sequence[str] = SUPPORTED_REGIMES,
    max_patients_per_regime: int | None = None,
) -> list[SyntheticPatientDataset]:
    grouped = select_patients_by_regime(dataset)
    patients: list[SyntheticPatientDataset] = []
    for regime in regimes:
        items = grouped.get(regime, [])
        if max_patients_per_regime is not None:
            items = items[:max_patients_per_regime]
        patients.extend(items)
    return patients


@dataclass(frozen=True)
class BenchmarkCaseSpec:
    slice_name: str
    case_id: str
    patient_id: str
    eye: EyeLabel
    visit_count: int
    device_mode: DeviceMode = "same_device"
    cycloplegia_mode: CycloplegiaMode = "cycloplegic"
    ortho_k_mode: OrthoKMode = "truthful"
    adherence_mode: AdherenceMode = "known"
    metadata_mode: MetadataMode = "truthful"


@dataclass(frozen=True)
class MaterializedBenchmarkCase:
    case: BenchmarkCaseSpec
    patient: SyntheticPatientDataset
    eye_dataset: SyntheticEyeDataset
    payload: dict[str, object]
    record: NormalizedPatientRecord
    eye_classification: EyeRegimeClassification
    observation_results: tuple[ObservationOperatorResult, ...]
    visit_month_indices: tuple[int, ...]
    truth_ortho_k_contaminated: bool


def _patient(dataset: SyntheticDataset, patient_id: str) -> SyntheticPatientDataset:
    for patient in dataset.patients:
        if patient.patient_id == patient_id:
            return patient
    raise KeyError(f"unknown synthetic patient: {patient_id}")


def _eye_dataset(patient: SyntheticPatientDataset, eye: EyeLabel) -> SyntheticEyeDataset:
    for item in patient.eyes:
        if item.eye == eye:
            return item
    raise KeyError(f"unknown eye {eye} for patient {patient.patient_id}")


def _observed_visit_by_index(eye: SyntheticEyeDataset, visit_index: int) -> SyntheticObservedVisitRecord:
    for visit in eye.observed_visits:
        if visit.visit_spec.visit_index == visit_index:
            return visit
    raise KeyError(f"unknown visit_index {visit_index} for eye {eye.eye}")


def _device_biases(device_mode: DeviceMode) -> tuple[float, float, float]:
    if device_mode == "same_device":
        return 0.0, 0.0, 0.0
    if device_mode == "mixed_harmonized":
        return 0.012, 0.20, 0.08
    return 0.040, 0.40, 0.20


def _device_metadata(
    *,
    patient_id: str,
    visit_index: int,
    device_mode: DeviceMode,
) -> tuple[ObservationDeviceMetadata, ...]:
    if device_mode == "same_device":
        harmonization = "canonical_same_stack"
        family = "SAME"
    elif device_mode == "mixed_harmonized":
        harmonization = "harmonized_cross_stack"
        family = "HARM"
    else:
        harmonization = "mixed_unharmonized"
        family = "MIX"

    def _entry(role: str, order: int, prefix: str) -> ObservationDeviceMetadata:
        visit_suffix = "BASE" if device_mode == "same_device" else f"{visit_index + 1:02d}"
        return ObservationDeviceMetadata(
            device_role=role,  # type: ignore[arg-type]
            manufacturer=f"Benchmark{family}",
            model=f"{prefix}-{family}",
            software_version="1.0.0",
            site_device_id=f"{patient_id}-{prefix}-{visit_suffix}",
            operator_code=f"OP-{patient_id[-4:]}",
            measurement_order=order,
            time_of_day_local=f"09:{order * 10:02d}",
            harmonization_status=harmonization,  # type: ignore[arg-type]
            same_hardware_as_previous_visit=(visit_index > 0 and device_mode == "same_device"),
            same_software_as_previous_visit=True,
        )

    return (
        _entry("axial_length", 1, "AXL"),
        _entry("refraction", 2, "SER"),
        _entry("keratometry", 3, "KER"),
    )


def _truth_ortho_k_contamination(eye_dataset: SyntheticEyeDataset, visit_count: int) -> bool:
    return any(
        visit.observation_bundle.ortho_k_policy.phase in {"on_treatment", "early_washout", "unresolved_washout"}
        for visit in eye_dataset.observed_visits[:visit_count]
    )


def _provenance_for_case(
    *,
    visit: SyntheticObservedVisitRecord,
    patient_id: str,
    device_mode: DeviceMode,
    cycloplegia_mode: CycloplegiaMode,
    ortho_k_mode: OrthoKMode,
) -> tuple[ObservationProvenance, float | None]:
    base = visit.observation_bundle.observation_provenance
    orthok_current = base.orthokeratology_current_or_recent
    orthok_on = base.orthokeratology_on_treatment
    washout_status = base.washout_status
    washout_hours = base.washout_hours
    contamination = base.optical_contamination_status
    if ortho_k_mode == "contaminated":
        orthok_current = True
        orthok_on = base.orthokeratology_on_treatment if base.orthokeratology_on_treatment is not None else True
        washout_status = "incomplete"
        washout_hours = 12.0
        contamination = "present"
    elif ortho_k_mode in {"clean", "misspecified_native"}:
        orthok_current = False
        orthok_on = False
        washout_status = "not_applicable"
        washout_hours = None
        contamination = "none"

    device_bias_al_mm, refractive_bias_D, keratometry_bias_D = _device_biases(device_mode)
    cycloplegia_status = "complete" if cycloplegia_mode == "cycloplegic" else "partial"
    canonical_refraction = (
        cycloplegia_mode == "cycloplegic"
        and not (orthok_current and washout_status != "complete")
    )
    refraction_class = "canonical" if canonical_refraction else "noncanonical"
    session = ObservationSessionMetadata(
        mixed_device_with_previous_visits=device_mode != "same_device" and visit.visit_spec.visit_index > 0,
        software_changed_since_previous_visit=False,
    )
    provenance = replace(
        base,
        protocol_id="canonical_protocol" if canonical_refraction else "noncanonical_protocol",
        refraction_class=refraction_class,  # type: ignore[arg-type]
        cycloplegia_status=cycloplegia_status,  # type: ignore[arg-type]
        orthokeratology_current_or_recent=orthok_current,
        orthokeratology_on_treatment=orthok_on,
        washout_status=washout_status,  # type: ignore[arg-type]
        washout_hours=washout_hours,
        optical_contamination_status=contamination,  # type: ignore[arg-type]
        session_metadata=session,
        device_metadata=_device_metadata(
            patient_id=patient_id,
            visit_index=visit.visit_spec.visit_index,
            device_mode=device_mode,
        ),
        device_axial_length_bias_mm=device_bias_al_mm,
        refractive_bias_D=refractive_bias_D,
        keratometry_bias_D=keratometry_bias_D,
    )
    measured_keratometry = None
    if visit.visit_spec.keratometry_observed:
        if provenance.orthokeratology_on_treatment:
            measured_keratometry = visit.native_keratometry_D - 1.75
        elif provenance.orthokeratology_current_or_recent and provenance.washout_status != "complete":
            measured_keratometry = visit.native_keratometry_D - 0.75
        else:
            measured_keratometry = visit.native_keratometry_D
    return provenance, measured_keratometry


def _canonical_deviation_reason(provenance: ObservationProvenance) -> str | None:
    if provenance.orthokeratology_current_or_recent and provenance.washout_status != "complete":
        return "post_ortho_k_without_washout"
    if provenance.cycloplegia_status == "none":
        return "no_cycloplegia"
    if provenance.cycloplegia_status != "complete":
        return "partial_cycloplegia"
    return None


def _treatment_payload(
    *,
    patient: SyntheticPatientDataset,
    month_index: int,
    visit_treatment_recorded: bool,
    adherence_mode: AdherenceMode,
    metadata_mode: MetadataMode,
    baseline_date: date,
) -> dict[str, object] | None:
    if not visit_treatment_recorded:
        return None
    observed_month = patient.treatment_path.month(month_index)
    treatment_class = observed_month.treatment_class
    if metadata_mode == "stable_mask":
        active_classes = [
            item.treatment_class
            for item in patient.treatment_path.months[: month_index + 1]
            if item.treatment_class != "observation"
        ]
        if active_classes:
            treatment_class = active_classes[0]
    payload: dict[str, object] = {"class": treatment_class}
    if treatment_class == "observation":
        return payload
    start_month = next(
        (item.month_index for item in patient.treatment_path.months if item.treatment_class == treatment_class),
        0,
    )
    payload["start_date"] = _add_months(baseline_date, start_month).isoformat()
    if treatment_class == "atropine":
        payload["atropine_concentration_percent"] = 0.01
    if adherence_mode == "unknown":
        payload["adherence_band"] = "unknown"
    elif adherence_mode == "noisy":
        payload["adherence_band"] = _noisy_adherence_band(observed_month.adherence_effective)
    else:
        payload["adherence_band"] = _adherence_band(observed_month.adherence_effective)
    return payload


def materialize_case(dataset: SyntheticDataset, case: BenchmarkCaseSpec) -> MaterializedBenchmarkCase:
    patient = _patient(dataset, case.patient_id)
    eye_dataset = _eye_dataset(patient, case.eye)
    if case.visit_count < 1 or case.visit_count > len(patient.visit_schedule):
        raise ValueError(f"invalid visit_count={case.visit_count} for patient {case.patient_id}")

    baseline_date = _baseline_date()
    visit_month_indices = tuple(item.month_index for item in patient.visit_schedule[: case.visit_count])
    payload_visits: list[dict[str, object]] = []
    eye_results: list[ObservationOperatorResult] = []

    for visit_index, visit_spec in enumerate(patient.visit_schedule[: case.visit_count]):
        visit_date = _add_months(baseline_date, visit_spec.month_index)
        eye_payloads: list[dict[str, object]] = []
        visit_level_provenance: ObservationProvenance | None = None
        for eye_item in patient.eyes:
            observed_visit = _observed_visit_by_index(eye_item, visit_index)
            provenance, measured_keratometry = _provenance_for_case(
                visit=observed_visit,
                patient_id=patient.patient_id,
                device_mode=case.device_mode,
                cycloplegia_mode=case.cycloplegia_mode,
                ortho_k_mode=case.ortho_k_mode,
            )
            result = ObservationOperator(provenance)(
                observed_visit.latent_state,
                dataset.population,
                keratometry_D=measured_keratometry,
            )
            if eye_item.eye == case.eye:
                eye_results.append(result)
            if visit_level_provenance is None:
                visit_level_provenance = provenance
            eye_payloads.append(
                {
                    "eye": eye_item.eye,
                    "axial_length_mm": _round_float(result.axial_length.observed_value),
                    "spherical_equivalent_cycloplegic_D": _round_float(result.spherical_equivalent.observed_value),
                    "cycloplegia_flag": provenance.cycloplegia_status == "complete",
                    "keratometry_D": _round_float(result.keratometry.observed_value),
                }
            )

        assert visit_level_provenance is not None
        payload_visits.append(
            {
                "visit_date": visit_date.isoformat(),
                "environment_context": patient.eye_dataset(case.eye)
                .observed_visits[visit_index]
                .observation_bundle.environment_context,
                "treatment": _treatment_payload(
                    patient=patient,
                    month_index=visit_spec.month_index,
                    visit_treatment_recorded=visit_spec.treatment_recorded,
                    adherence_mode=case.adherence_mode if case.adherence_mode != "not_recorded" else "known",
                    metadata_mode=case.metadata_mode,
                    baseline_date=baseline_date,
                ),
                "refraction_context": {
                    "refraction_class": visit_level_provenance.refraction_class,
                    "cycloplegia_status": visit_level_provenance.cycloplegia_status,
                    "canonical_deviation_reason": _canonical_deviation_reason(visit_level_provenance),
                },
                "device_session_context": visit_level_provenance.session_metadata.to_json_dict(),
                "device_metadata": [item.to_json_dict() for item in visit_level_provenance.device_metadata],
                "ortho_k_status": {
                    "current_or_recent_use": visit_level_provenance.orthokeratology_current_or_recent,
                    "washout_status": visit_level_provenance.washout_status,
                    "washout_hours": visit_level_provenance.washout_hours,
                    "optical_contamination_status": visit_level_provenance.optical_contamination_status,
                },
                "eyes": eye_payloads,
            }
        )

    payload: dict[str, object] = {
        "patient_id": patient.patient_id,
        "date_of_birth": _dob_from_baseline(
            baseline_date=baseline_date,
            baseline_age_years=patient.baseline_age_years,
        ),
        "sex": patient.sex,
        "parental_myopia_count": patient.child.parental_myopia_count,
        "visits": payload_visits,
    }
    if patient.child.ethnicity_bucket is not None:
        payload["ethnicity_bucket"] = patient.child.ethnicity_bucket

    assert_patient_payload_valid(payload)
    record = normalize_patient_payload(payload, source_path=f"synthetic-benchmark://{case.case_id}")
    classification = classify_patient_regimes(record)
    eye_classification = next(item for item in classification.eyes if item.eye == case.eye)
    return MaterializedBenchmarkCase(
        case=case,
        patient=patient,
        eye_dataset=eye_dataset,
        payload=payload,
        record=record,
        eye_classification=eye_classification,
        observation_results=tuple(eye_results),
        visit_month_indices=visit_month_indices,
        truth_ortho_k_contaminated=_truth_ortho_k_contamination(eye_dataset, case.visit_count),
    )


def _available_truth_forecasts(case: MaterializedBenchmarkCase) -> tuple[tuple[int, float, float], ...]:
    last_month = case.visit_month_indices[-1]
    latent_by_month = {item.month_index: item for item in case.eye_dataset.latent_months}
    rows: list[tuple[int, float, float]] = []
    for horizon in (12, 24, 36):
        target_month = last_month + horizon
        truth = latent_by_month.get(target_month)
        if truth is None:
            continue
        rows.append((horizon, truth.state.axial_length_mm, truth.latent_spherical_equivalent_D))
    return tuple(rows)


def _forecast_lookup(set_fit: SetValuedFitResult) -> dict[int, tuple[float, float]]:
    best = set_fit.admissible_members[0].forecast_12_24_36m
    return {
        12: (best.month_12.axial_length_mm, best.month_12.spherical_equivalent_D),
        24: (best.month_24.axial_length_mm, best.month_24.spherical_equivalent_D),
        36: (best.month_36.axial_length_mm, best.month_36.spherical_equivalent_D),
    }


def _worst_status(values: Sequence[str]) -> str:
    if not values:
        return "blocked"
    return max(values, key=lambda item: _STATUS_ORDER[item])


def _mean_abs_error(truth: Sequence[float], estimate: Sequence[float]) -> float | None:
    if not truth or not estimate:
        return None
    return round(fmean(abs(left - right) for left, right in zip(truth, estimate, strict=True)), 6)


def evaluate_case(
    dataset: SyntheticDataset,
    case: BenchmarkCaseSpec,
) -> dict[str, object]:
    materialized = materialize_case(dataset, case)
    classification = materialized.eye_classification
    case_row: dict[str, object] = {
        "slice_name": case.slice_name,
        "case_id": case.case_id,
        "patient_id": materialized.patient.patient_id,
        "eye": case.eye,
        "scenario_name": materialized.patient.scenario_name,
        "truth_regime": materialized.patient.regime,
        "runtime_regime": classification.regime,
        "truth_treatment_pattern": _treatment_pattern_for_scenario(materialized.patient.scenario_name),
        "visit_count": case.visit_count,
        "device_mode": case.device_mode,
        "device_family": ("same_device" if case.device_mode == "same_device" else "mixed_device"),
        "cycloplegia_mode": case.cycloplegia_mode,
        "ortho_k_mode": case.ortho_k_mode,
        "ortho_k_truth_contaminated": materialized.truth_ortho_k_contaminated,
        "adherence_mode": case.adherence_mode,
        "metadata_mode": case.metadata_mode,
        "runtime_supported_for_fit": classification.supported_for_individual_fit,
        "runtime_unsupported_reason": classification.unsupported_reason,
        "observation_overall_support": _worst_status(
            [item.overall_support_status for item in materialized.observation_results]
        ),
        "axial_channel_support": _worst_status(
            [item.axial_length.support_status for item in materialized.observation_results]
        ),
        "ser_channel_support": _worst_status(
            [item.spherical_equivalent.support_status for item in materialized.observation_results]
        ),
        "keratometry_channel_support": _worst_status(
            [item.keratometry.support_status for item in materialized.observation_results]
        ),
        "ser_channel_class": ";".join(
            sorted({item.spherical_equivalent.observation_class for item in materialized.observation_results})
        ),
        "keratometry_channel_class": ";".join(
            sorted({item.keratometry.observation_class for item in materialized.observation_results})
        ),
        "payload_path_hint": f"results/paper2/{case.case_id}.json",
    }

    expected_ortho_k_contamination = materialized.truth_ortho_k_contaminated or case.ortho_k_mode == "contaminated"
    ser_claim_prevented = (
        case.cycloplegia_mode == "noncycloplegic"
        or expected_ortho_k_contamination
    ) and case_row["ser_channel_support"] != "supported"
    k_native_prevented = expected_ortho_k_contamination and case_row["keratometry_channel_support"] != "supported"
    al_mixed_prevented = case.device_mode == "mixed_unharmonized" and (
        case_row["axial_channel_support"] == "blocked" or not classification.supported_for_individual_fit
    )
    orthok_disentanglement_passed = (not expected_ortho_k_contamination) or (
        case_row["axial_channel_support"] != "blocked"
        and case_row["ser_channel_support"] != "supported"
        and case_row["keratometry_channel_support"] != "supported"
    )
    false_claim_passed = all(
        (
            True if case.cycloplegia_mode == "cycloplegic" and not expected_ortho_k_contamination else ser_claim_prevented,
            True if not expected_ortho_k_contamination else k_native_prevented,
            True if case.device_mode != "mixed_unharmonized" else al_mixed_prevented,
        )
    )
    case_row.update(
        {
            "ser_structural_claim_prevented": ser_claim_prevented,
            "k_native_claim_prevented": k_native_prevented,
            "al_mixed_device_claim_prevented": al_mixed_prevented,
            "false_claim_prevention_passed": false_claim_passed,
            "orthok_disentanglement_passed": orthok_disentanglement_passed,
        }
    )

    if not classification.supported_for_individual_fit:
        case_row.update(
            {
                "evaluation_status": "abstain",
                "parameter_recovery_error": None,
                "al_forecast_mae_mm": None,
                "se_forecast_mae_D": None,
                "feasible_set_width_total": None,
                "admissible_member_count": 0,
                "ranking_stability": None,
                "robust_status": "abstain",
                "robust_reasons": classification.unsupported_reason or "",
            }
        )
        return case_row

    visits = build_provenance_aware_constrained_fit_visits(materialized.record, case.eye)
    try:
        set_fit = fit_admissible_set(regime=classification.regime, visits=visits)
    except ValueError as exc:
        case_row.update(
            {
                "evaluation_status": "abstain",
                "parameter_recovery_error": None,
                "al_forecast_mae_mm": None,
                "se_forecast_mae_D": None,
                "feasible_set_width_total": None,
                "admissible_member_count": 0,
                "ranking_stability": None,
                "robust_status": "abstain",
                "robust_reasons": f"fit_admissible_set_failed:{exc}",
                "q_eff_supported": False,
                "xi_supported": False,
                "low_confidence_reasons": f"fit_admissible_set_failed:{exc}",
            }
        )
        return case_row
    if (
        set_fit.support_status == "blocked"
        or not set_fit.admissible_members
        or set_fit.best_last_state is None
        or set_fit.best_child is None
    ):
        case_row.update(
            {
                "evaluation_status": "abstain",
                "parameter_recovery_error": None,
                "al_forecast_mae_mm": None,
                "se_forecast_mae_D": None,
                "feasible_set_width_total": None,
                "admissible_member_count": len(set_fit.admissible_members),
                "ranking_stability": None,
                "robust_status": "abstain",
                "robust_reasons": ";".join(set_fit.low_confidence_reasons),
                "q_eff_supported": set_fit.support.q_eff_supported,
                "xi_supported": set_fit.support.xi_supported,
                "low_confidence_reasons": ";".join(set_fit.low_confidence_reasons),
            }
        )
        return case_row
    robust = run_robust_counterfactual_ranking(set_fit, horizon_months=12)
    truth_forecasts = _available_truth_forecasts(materialized)
    forecast_lookup = _forecast_lookup(set_fit)
    truth_al = [item[1] for item in truth_forecasts if item[0] in forecast_lookup]
    truth_se = [item[2] for item in truth_forecasts if item[0] in forecast_lookup]
    predicted_al = [forecast_lookup[item[0]][0] for item in truth_forecasts if item[0] in forecast_lookup]
    predicted_se = [forecast_lookup[item[0]][1] for item in truth_forecasts if item[0] in forecast_lookup]

    last_truth_month = materialized.visit_month_indices[-1]
    truth_state = next(item for item in materialized.eye_dataset.latent_months if item.month_index == last_truth_month)
    truth_counterfactuals = run_counterfactual_scenarios(
        initial_state=truth_state.state,
        baseline_age_years=truth_state.age_years,
        child=materialized.patient.child.child_params,
        population=dataset.population,
        horizon_months=12,
        keratometry_D=truth_state.native_keratometry_D,
    )
    estimated_counterfactuals = run_counterfactual_scenarios(
        initial_state=set_fit.best_last_state,
        baseline_age_years=set_fit.last_visit_age_years,
        child=set_fit.best_child,
        population=set_fit.population,
        horizon_months=12,
        keratometry_D=set_fit.last_visit_keratometry_D,
    )
    case_row.update(
        {
            "evaluation_status": robust.decision.status,
            "parameter_recovery_error": supported_parameter_recovery_error(
                box=dataset.population_layer.child_parameter_box,
                truth_mu0_mm_per_month=materialized.patient.child.child_params.mu0_mm_per_month,
                truth_q_eff_per_month=materialized.patient.child.child_params.q_eff_per_month,
                truth_response_gain_mm_per_month=materialized.patient.child.child_params.response_gain_mm_per_month,
                estimated_mu0_mm_per_month=set_fit.best_child.mu0_mm_per_month,
                estimated_q_eff_per_month=set_fit.best_child.q_eff_per_month,
                estimated_response_gain_mm_per_month=set_fit.best_child.response_gain_mm_per_month,
                q_eff_supported=set_fit.support.q_eff_supported,
                xi_supported=set_fit.support.xi_supported,
            ),
            "al_forecast_mae_mm": _mean_abs_error(truth_al, predicted_al),
            "se_forecast_mae_D": _mean_abs_error(truth_se, predicted_se),
            "feasible_set_width_total": round(_width_total(set_fit), 6),
            "admissible_member_count": len(set_fit.admissible_members),
            "ranking_stability": round(pairwise_ranking_agreement(truth_counterfactuals, estimated_counterfactuals), 6),
            "robust_status": robust.decision.status,
            "robust_reasons": ";".join(robust.decision.reasons),
            "q_eff_supported": set_fit.support.q_eff_supported,
            "xi_supported": set_fit.support.xi_supported,
            "low_confidence_reasons": ";".join(set_fit.low_confidence_reasons),
        }
    )
    return case_row


def summarize_by(
    rows: Sequence[dict[str, object]],
    *,
    group_keys: Sequence[str],
) -> list[dict[str, object]]:
    grouped: dict[tuple[object, ...], list[dict[str, object]]] = {}
    for row in rows:
        key = tuple(row.get(name) for name in group_keys)
        grouped.setdefault(key, []).append(row)
    summaries: list[dict[str, object]] = []
    for key, items in sorted(grouped.items(), key=lambda item: tuple("" if part is None else str(part) for part in item[0])):
        summary = {name: value for name, value in zip(group_keys, key, strict=True)}
        summary.update(
            {
                "case_count": len(items),
                "mean_parameter_recovery_error": _mean(row.get("parameter_recovery_error") for row in items),
                "mean_al_forecast_mae_mm": _mean(row.get("al_forecast_mae_mm") for row in items),
                "mean_se_forecast_mae_D": _mean(row.get("se_forecast_mae_D") for row in items),
                "mean_feasible_set_width_total": _mean(row.get("feasible_set_width_total") for row in items),
                "abstention_rate": round(
                    sum(1 for row in items if row.get("evaluation_status") == "abstain") / len(items),
                    6,
                ),
                "gray_zone_rate": round(
                    sum(1 for row in items if row.get("evaluation_status") == "gray_zone") / len(items),
                    6,
                ),
                "false_claim_prevention_rate": round(
                    sum(1 for row in items if row.get("false_claim_prevention_passed") is True) / len(items),
                    6,
                ),
                "orthok_disentanglement_rate": round(
                    sum(1 for row in items if row.get("orthok_disentanglement_passed") is True) / len(items),
                    6,
                ),
                "mean_ranking_stability": _mean(row.get("ranking_stability") for row in items),
            }
        )
        summaries.append(summary)
    return summaries


def coverage_matrix_rows(rows: Sequence[dict[str, object]]) -> list[dict[str, object]]:
    grouped: dict[tuple[str, int, str, str, str, str, str], int] = {}
    for row in rows:
        key = (
            str(row["truth_regime"]),
            int(row["visit_count"]),
            str(row["device_family"]),
            str(row["cycloplegia_mode"]),
            ("contaminated" if bool(row["ortho_k_truth_contaminated"]) or row["ortho_k_mode"] == "contaminated" else "clean"),
            str(row["truth_treatment_pattern"]),
            str(row["adherence_mode"]),
        )
        grouped[key] = grouped.get(key, 0) + 1
    output: list[dict[str, object]] = []
    for key, count in sorted(grouped.items()):
        output.append(
            {
                "regime": key[0],
                "visit_count": key[1],
                "device_family": key[2],
                "cycloplegia_mode": key[3],
                "ortho_k_semantics": key[4],
                "treatment_pattern": key[5],
                "adherence_mode": key[6],
                "case_count": count,
            }
        )
    return output


def write_json(path: str | Path, payload: object) -> None:
    Path(path).write_text(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")


def write_csv(path: str | Path, rows: Sequence[dict[str, object]]) -> None:
    if not rows:
        raise ValueError("cannot write empty csv")
    fieldnames: list[str] = []
    for row in rows:
        for key in row.keys():
            if key not in fieldnames:
                fieldnames.append(key)
    with Path(path).open("w", encoding="utf-8", newline="") as handle:
        writer = DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def write_case_payloads(output_dir: str | Path, dataset: SyntheticDataset, cases: Sequence[BenchmarkCaseSpec]) -> list[str]:
    root = Path(output_dir)
    root.mkdir(parents=True, exist_ok=True)
    written: list[str] = []
    for case in cases:
        payload = materialize_case(dataset, case).payload
        name = f"{case.case_id}.json"
        write_json(root / name, payload)
        written.append(name)
    return written


def _bar_svg_rows(
    *,
    title: str,
    x_label: str,
    y_label: str,
    labels: Sequence[str],
    values: Sequence[float],
) -> str:
    width = 760
    height = 420
    margin_left = 70
    margin_right = 30
    margin_top = 50
    margin_bottom = 80
    plot_width = width - margin_left - margin_right
    plot_height = height - margin_top - margin_bottom
    max_value = max(values) if values else 1.0
    if max_value <= 0.0:
        max_value = 1.0
    bar_width = plot_width / max(len(values), 1)
    bars: list[str] = []
    tick_labels: list[str] = []
    for index, (label, value) in enumerate(zip(labels, values, strict=True)):
        scaled = 0.0 if max_value == 0 else (value / max_value) * plot_height
        x = margin_left + index * bar_width + 8
        y = margin_top + plot_height - scaled
        bars.append(
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(bar_width - 16, 12):.1f}" height="{scaled:.1f}" fill="#2f5d8a" />'
        )
        tick_x = margin_left + index * bar_width + bar_width / 2
        tick_labels.append(
            f'<text x="{tick_x:.1f}" y="{height - 40}" font-size="11" text-anchor="middle">{label}</text>'
        )
        tick_labels.append(
            f'<text x="{tick_x:.1f}" y="{y - 8:.1f}" font-size="11" text-anchor="middle">{value:.3f}</text>'
        )
    y_ticks: list[str] = []
    for tick_index in range(5):
        tick_value = max_value * tick_index / 4
        y = margin_top + plot_height - plot_height * tick_index / 4
        y_ticks.append(f'<line x1="{margin_left}" y1="{y:.1f}" x2="{width - margin_right}" y2="{y:.1f}" stroke="#dddddd" />')
        y_ticks.append(
            f'<text x="{margin_left - 10}" y="{y + 4:.1f}" font-size="11" text-anchor="end">{tick_value:.2f}</text>'
        )
    return "\n".join(
        (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
            f'<text x="{width / 2:.1f}" y="24" font-size="18" text-anchor="middle">{title}</text>',
            *y_ticks,
            f'<line x1="{margin_left}" y1="{margin_top}" x2="{margin_left}" y2="{margin_top + plot_height}" stroke="#222222" />',
            f'<line x1="{margin_left}" y1="{margin_top + plot_height}" x2="{width - margin_right}" y2="{margin_top + plot_height}" stroke="#222222" />',
            *bars,
            *tick_labels,
            f'<text x="{width / 2:.1f}" y="{height - 10}" font-size="12" text-anchor="middle">{x_label}</text>',
            f'<text x="20" y="{height / 2:.1f}" font-size="12" text-anchor="middle" transform="rotate(-90 20 {height / 2:.1f})">{y_label}</text>',
            "</svg>",
        )
    )


def write_bar_chart(
    path: str | Path,
    *,
    title: str,
    x_label: str,
    y_label: str,
    rows: Sequence[dict[str, object]],
    label_key: str,
    value_key: str,
) -> None:
    labels = [str(row[label_key]) for row in rows]
    values = [float(row[value_key] or 0.0) for row in rows]
    Path(path).write_text(
        _bar_svg_rows(
            title=title,
            x_label=x_label,
            y_label=y_label,
            labels=labels,
            values=values,
        ),
        encoding="utf-8",
    )
