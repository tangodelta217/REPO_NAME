from __future__ import annotations

from dataclasses import dataclass, field, replace
from json import dumps
from random import Random
from typing import Literal

from myopia_twin.domain.types import EyeLabel, TreatmentClass
from myopia_twin.model.minimal import (
    MinimalState,
    PopulationParams,
    canonical_step,
    emmetropic_axial_length,
    observe_spherical_equivalent,
    structural_treatment_signal_mm_per_month,
)
from myopia_twin.model.symbols import age_years_for_month_offset
from myopia_twin.population.frozen import FrozenPopulationLayer, frozen_population_layer_v1
from myopia_twin.synthetic.child_generator import (
    SyntheticChildSpec,
    SyntheticEyeBaseline,
    generate_child_spec,
)
from myopia_twin.synthetic.priors import (
    SyntheticDatasetConfig,
    SyntheticFieldProvenance,
    SyntheticRegime,
    field_provenance_catalog_v1,
)
from myopia_twin.synthetic.provenance_generator import (
    SyntheticObservationBundle,
    SyntheticProvenancePlan,
    generate_observation_bundle,
    generate_provenance_plan,
)
from myopia_twin.synthetic.treatment_paths import (
    SyntheticTreatmentMonth,
    SyntheticTreatmentPath,
    available_treatment_scenarios,
    generate_treatment_path,
)
from myopia_twin.synthetic.visit_schedule import ObservedVisitSpec, generate_visit_schedule

InferencePosture = Literal["evaluable", "low_confidence", "abstain"]
ValidationCheckName = Literal[
    "structural_monotonicity",
    "units",
    "latent_observed_consistency",
    "ortho_k_semantics",
    "provenance_semantics",
]

_ALLOWED_PROVENANCE_CLASSES = {
    "evidence_backed",
    "design_choice",
    "synthetic_assumption",
}


def _float_or_none(value: float | None) -> float | None:
    if value is None:
        return None
    return round(value, 6)


def _json_provenance_map(
    field_provenance: dict[str, SyntheticFieldProvenance],
) -> dict[str, dict[str, object]]:
    return {
        key: value.to_json_dict()
        for key, value in sorted(field_provenance.items())
    }


def _statement_class_map(field_provenance: dict[str, SyntheticFieldProvenance]) -> dict[str, str]:
    return {
        key: value.statement_class
        for key, value in sorted(field_provenance.items())
    }


def _json_text(value: object) -> str:
    return dumps(value, sort_keys=True, ensure_ascii=True)


def _population_with_beta_c_library(
    beta_c_library_key: str,
) -> tuple[FrozenPopulationLayer, PopulationParams]:
    layer = frozen_population_layer_v1()
    if beta_c_library_key not in layer.beta_C_sensitivity_library:
        valid = ", ".join(sorted(layer.beta_C_sensitivity_library))
        raise ValueError(f"unknown beta_C sensitivity library '{beta_c_library_key}'. valid: {valid}")
    population = replace(
        layer.nominal_population,
        beta_C_signature=layer.beta_C_sensitivity_library[beta_c_library_key],
    )
    return layer, population


def _weighted_regime_draw(rng: Random, config: SyntheticDatasetConfig) -> SyntheticRegime:
    draw = rng.random()
    cumulative = 0.0
    for regime, weight in config.regime_mix:
        cumulative += weight
        if draw <= cumulative:
            return regime
    return config.regime_mix[-1][0]


def _select_regime(
    *,
    rng: Random,
    config: SyntheticDatasetConfig,
    patient_index: int,
) -> SyntheticRegime:
    if patient_index < len(config.forced_regime_sequence):
        return config.forced_regime_sequence[patient_index]
    return _weighted_regime_draw(rng, config)


def _select_scenario(
    *,
    rng: Random,
    config: SyntheticDatasetConfig,
    patient_index: int,
) -> str:
    if patient_index < len(config.forced_scenarios):
        return config.forced_scenarios[patient_index]
    scenarios = available_treatment_scenarios()
    return scenarios[rng.randrange(len(scenarios))]


def _corneal_radius_mm(keratometry_D: float | None) -> float | None:
    if keratometry_D is None or keratometry_D <= 0.0:
        return None
    return 337.5 / keratometry_D


def _al_cr_ratio(axial_length_mm: float | None, keratometry_D: float | None) -> float | None:
    radius = _corneal_radius_mm(keratometry_D)
    if axial_length_mm is None or radius is None or radius <= 0.0:
        return None
    return axial_length_mm / radius


def _oct_sidecar(enabled: bool) -> dict[str, object]:
    if not enabled:
        return {}
    return {
        "constraint_role": "placeholder_only",
        "choroid_thickness_um": None,
        "oct_signal_quality": None,
    }


def _baseline_state(
    *,
    baseline_age_years: float,
    eye_baseline: SyntheticEyeBaseline,
    child: SyntheticChildSpec,
    population: PopulationParams,
    treatment_month: SyntheticTreatmentMonth,
) -> MinimalState:
    l_em = emmetropic_axial_length(baseline_age_years, population.reference)
    inhibition = (
        child.child_params.q_eff_per_month * (eye_baseline.axial_length_mm_0 - l_em)
        + structural_treatment_signal_mm_per_month(
            treatment_month.control,
            child.child_params,
            population,
        )
    )
    return MinimalState(
        axial_length_mm=eye_baseline.axial_length_mm_0,
        inhibition_mm_per_month=inhibition,
        refractive_offset_D=eye_baseline.non_axial_offset_D_0,
    )


@dataclass(frozen=True)
class SyntheticLatentMonthRecord:
    patient_id: str
    pseudonym: str
    sex: str
    eye: EyeLabel
    regime: SyntheticRegime
    scenario_name: str
    month_index: int
    age_years: float
    baseline_age_years: float
    state: MinimalState
    latent_spherical_equivalent_D: float
    native_keratometry_D: float
    treatment_month: SyntheticTreatmentMonth
    al_cr_ratio: float | None
    corneal_radius_mm: float | None
    oct_sidecar: dict[str, object]
    field_provenance: dict[str, SyntheticFieldProvenance]

    def to_json_dict(self) -> dict[str, object]:
        return {
            "age_years": _float_or_none(self.age_years),
            "al_cr_ratio": _float_or_none(self.al_cr_ratio),
            "baseline_age_years": _float_or_none(self.baseline_age_years),
            "corneal_radius_mm": _float_or_none(self.corneal_radius_mm),
            "eye": self.eye,
            "field_provenance": _json_provenance_map(self.field_provenance),
            "latent_state": {
                "axial_length_mm": _float_or_none(self.state.axial_length_mm),
                "inhibition_mm_per_month": _float_or_none(self.state.inhibition_mm_per_month),
                "refractive_offset_D": _float_or_none(self.state.refractive_offset_D),
            },
            "latent_spherical_equivalent_D": _float_or_none(self.latent_spherical_equivalent_D),
            "month_index": self.month_index,
            "native_keratometry_D": _float_or_none(self.native_keratometry_D),
            "oct_sidecar": self.oct_sidecar,
            "patient_id": self.patient_id,
            "pseudonym": self.pseudonym,
            "regime": self.regime,
            "scenario_name": self.scenario_name,
            "sex": self.sex,
            "treatment_month": self.treatment_month.to_json_dict(),
        }

    def to_flat_row(self) -> dict[str, object]:
        return {
            "record_kind": "latent_month",
            "patient_id": self.patient_id,
            "pseudonym": self.pseudonym,
            "sex": self.sex,
            "eye": self.eye,
            "regime": self.regime,
            "scenario_name": self.scenario_name,
            "month_index": self.month_index,
            "visit_index": None,
            "age_years": _float_or_none(self.age_years),
            "baseline_age_years": _float_or_none(self.baseline_age_years),
            "latent_axial_length_mm": _float_or_none(self.state.axial_length_mm),
            "latent_inhibition_mm_per_month": _float_or_none(self.state.inhibition_mm_per_month),
            "latent_refractive_offset_D": _float_or_none(self.state.refractive_offset_D),
            "latent_spherical_equivalent_D": _float_or_none(self.latent_spherical_equivalent_D),
            "native_keratometry_D": _float_or_none(self.native_keratometry_D),
            "treatment_class_true": self.treatment_month.treatment_class,
            "treatment_class_recorded": None,
            "adherence_effective_true": _float_or_none(self.treatment_month.adherence_effective),
            "adherence_known_true": self.treatment_month.adherence_known,
            "episode_state": self.treatment_month.episode_state,
            "control_atropine": _float_or_none(self.treatment_month.control.atropine),
            "control_spectacles": _float_or_none(self.treatment_month.control.spectacles),
            "control_soft_contact": _float_or_none(self.treatment_month.control.soft_contact),
            "control_orthokeratology": _float_or_none(self.treatment_month.control.orthokeratology),
            "control_environment": _float_or_none(self.treatment_month.control.environment),
            "memory_atropine": _float_or_none(self.treatment_month.exogenous_memory.get("atropine")),
            "memory_spectacles": _float_or_none(self.treatment_month.exogenous_memory.get("spectacles")),
            "memory_soft_contact": _float_or_none(self.treatment_month.exogenous_memory.get("soft_contact")),
            "memory_orthokeratology": _float_or_none(
                self.treatment_month.exogenous_memory.get("orthokeratology")
            ),
            "memory_environment": _float_or_none(self.treatment_month.exogenous_memory.get("environment")),
            "overall_support_status": None,
            "ortho_k_phase": None,
            "observed_axial_length_mm": None,
            "observed_spherical_equivalent_D": None,
            "observed_keratometry_D": None,
            "fit_axial_length_mm": None,
            "fit_spherical_equivalent_D": None,
            "fit_keratometry_D": None,
            "al_observation_class": None,
            "ser_observation_class": None,
            "k_observation_class": None,
            "al_cr_ratio": _float_or_none(self.al_cr_ratio),
            "corneal_radius_mm": _float_or_none(self.corneal_radius_mm),
            "oct_sidecar_json": _json_text(self.oct_sidecar),
            "orthokeratology_contamination_active": self.treatment_month.orthokeratology_contamination_active,
            "cessation_stress_test": self.treatment_month.cessation_stress_test,
            "field_provenance_classes_json": _json_text(_statement_class_map(self.field_provenance)),
        }


@dataclass(frozen=True)
class SyntheticObservedVisitRecord:
    patient_id: str
    pseudonym: str
    sex: str
    eye: EyeLabel
    regime: SyntheticRegime
    scenario_name: str
    visit_spec: ObservedVisitSpec
    age_years: float
    baseline_age_years: float
    latent_state: MinimalState
    latent_spherical_equivalent_D: float
    native_keratometry_D: float
    treatment_month: SyntheticTreatmentMonth
    observation_bundle: SyntheticObservationBundle
    al_cr_ratio_native: float | None
    al_cr_ratio_observed: float | None
    corneal_radius_mm_native: float | None
    corneal_radius_mm_observed: float | None
    oct_sidecar: dict[str, object]
    field_provenance: dict[str, SyntheticFieldProvenance]

    def to_json_dict(self) -> dict[str, object]:
        observation_result = self.observation_bundle.observation_result
        return {
            "age_years": _float_or_none(self.age_years),
            "al_cr_ratio_native": _float_or_none(self.al_cr_ratio_native),
            "al_cr_ratio_observed": _float_or_none(self.al_cr_ratio_observed),
            "baseline_age_years": _float_or_none(self.baseline_age_years),
            "corneal_radius_mm_native": _float_or_none(self.corneal_radius_mm_native),
            "corneal_radius_mm_observed": _float_or_none(self.corneal_radius_mm_observed),
            "eye": self.eye,
            "field_provenance": _json_provenance_map(self.field_provenance),
            "latent_state": {
                "axial_length_mm": _float_or_none(self.latent_state.axial_length_mm),
                "inhibition_mm_per_month": _float_or_none(self.latent_state.inhibition_mm_per_month),
                "refractive_offset_D": _float_or_none(self.latent_state.refractive_offset_D),
            },
            "latent_spherical_equivalent_D": _float_or_none(self.latent_spherical_equivalent_D),
            "native_keratometry_D": _float_or_none(self.native_keratometry_D),
            "observation_bundle": self.observation_bundle.to_json_dict(),
            "observed_channels": {
                "axial_length_mm": _float_or_none(observation_result.axial_length.observed_value),
                "fit_axial_length_mm": _float_or_none(observation_result.axial_length.fit_value),
                "fit_keratometry_D": _float_or_none(observation_result.keratometry.fit_value),
                "fit_spherical_equivalent_D": _float_or_none(
                    observation_result.spherical_equivalent.fit_value
                ),
                "keratometry_D": _float_or_none(observation_result.keratometry.observed_value),
                "spherical_equivalent_D": _float_or_none(
                    observation_result.spherical_equivalent.observed_value
                ),
            },
            "oct_sidecar": self.oct_sidecar,
            "patient_id": self.patient_id,
            "pseudonym": self.pseudonym,
            "regime": self.regime,
            "scenario_name": self.scenario_name,
            "sex": self.sex,
            "treatment_month": self.treatment_month.to_json_dict(),
            "visit_spec": self.visit_spec.to_json_dict(),
        }

    def to_flat_row(self) -> dict[str, object]:
        result = self.observation_bundle.observation_result
        provenance = self.observation_bundle.observation_provenance
        policy = self.observation_bundle.ortho_k_policy
        devices = {
            item.device_role: item
            for item in provenance.device_metadata
        }
        return {
            "record_kind": "observed_visit",
            "patient_id": self.patient_id,
            "pseudonym": self.pseudonym,
            "sex": self.sex,
            "eye": self.eye,
            "regime": self.regime,
            "scenario_name": self.scenario_name,
            "month_index": self.visit_spec.month_index,
            "visit_index": self.visit_spec.visit_index,
            "age_years": _float_or_none(self.age_years),
            "baseline_age_years": _float_or_none(self.baseline_age_years),
            "latent_axial_length_mm": _float_or_none(self.latent_state.axial_length_mm),
            "latent_inhibition_mm_per_month": _float_or_none(self.latent_state.inhibition_mm_per_month),
            "latent_refractive_offset_D": _float_or_none(self.latent_state.refractive_offset_D),
            "latent_spherical_equivalent_D": _float_or_none(self.latent_spherical_equivalent_D),
            "native_keratometry_D": _float_or_none(self.native_keratometry_D),
            "treatment_class_true": self.treatment_month.treatment_class,
            "treatment_class_recorded": (
                self.treatment_month.treatment_class if self.visit_spec.treatment_recorded else None
            ),
            "adherence_effective_true": _float_or_none(self.treatment_month.adherence_effective),
            "adherence_known_true": self.treatment_month.adherence_known,
            "episode_state": self.treatment_month.episode_state,
            "control_atropine": _float_or_none(self.treatment_month.control.atropine),
            "control_spectacles": _float_or_none(self.treatment_month.control.spectacles),
            "control_soft_contact": _float_or_none(self.treatment_month.control.soft_contact),
            "control_orthokeratology": _float_or_none(self.treatment_month.control.orthokeratology),
            "control_environment": _float_or_none(self.treatment_month.control.environment),
            "memory_atropine": _float_or_none(self.treatment_month.exogenous_memory.get("atropine")),
            "memory_spectacles": _float_or_none(self.treatment_month.exogenous_memory.get("spectacles")),
            "memory_soft_contact": _float_or_none(self.treatment_month.exogenous_memory.get("soft_contact")),
            "memory_orthokeratology": _float_or_none(
                self.treatment_month.exogenous_memory.get("orthokeratology")
            ),
            "memory_environment": _float_or_none(self.treatment_month.exogenous_memory.get("environment")),
            "overall_support_status": result.overall_support_status,
            "ortho_k_phase": policy.phase,
            "observed_axial_length_mm": _float_or_none(result.axial_length.observed_value),
            "observed_spherical_equivalent_D": _float_or_none(result.spherical_equivalent.observed_value),
            "observed_keratometry_D": _float_or_none(result.keratometry.observed_value),
            "fit_axial_length_mm": _float_or_none(result.axial_length.fit_value),
            "fit_spherical_equivalent_D": _float_or_none(result.spherical_equivalent.fit_value),
            "fit_keratometry_D": _float_or_none(result.keratometry.fit_value),
            "al_observation_class": result.axial_length.observation_class,
            "ser_observation_class": result.spherical_equivalent.observation_class,
            "k_observation_class": result.keratometry.observation_class,
            "al_support_status": result.axial_length.support_status,
            "ser_support_status": result.spherical_equivalent.support_status,
            "k_support_status": result.keratometry.support_status,
            "cycloplegia_status": provenance.cycloplegia_status,
            "refraction_class": provenance.refraction_class,
            "washout_status": provenance.washout_status,
            "washout_hours": _float_or_none(provenance.washout_hours),
            "optical_contamination_status": provenance.optical_contamination_status,
            "device_case": self.observation_bundle.provenance_plan.device_case,
            "mixed_device_with_previous_visits": provenance.session_metadata.mixed_device_with_previous_visits,
            "software_changed_since_previous_visit": provenance.session_metadata.software_changed_since_previous_visit,
            "axial_length_device_model": devices.get("axial_length").model if devices.get("axial_length") else None,
            "refraction_device_model": devices.get("refraction").model if devices.get("refraction") else None,
            "keratometry_device_model": devices.get("keratometry").model if devices.get("keratometry") else None,
            "axial_length_software_version": (
                devices.get("axial_length").software_version if devices.get("axial_length") else None
            ),
            "refraction_software_version": (
                devices.get("refraction").software_version if devices.get("refraction") else None
            ),
            "keratometry_software_version": (
                devices.get("keratometry").software_version if devices.get("keratometry") else None
            ),
            "operator_code": self.observation_bundle.provenance_plan.operator_code,
            "reason_codes_json": _json_text(result.reason_codes),
            "environment_context_json": _json_text(self.observation_bundle.environment_context),
            "measured_keratometry_input_D": _float_or_none(
                self.observation_bundle.measured_keratometry_input_D
            ),
            "al_cr_ratio": _float_or_none(self.al_cr_ratio_observed),
            "al_cr_ratio_native": _float_or_none(self.al_cr_ratio_native),
            "corneal_radius_mm": _float_or_none(self.corneal_radius_mm_observed),
            "corneal_radius_mm_native": _float_or_none(self.corneal_radius_mm_native),
            "oct_sidecar_json": _json_text(self.oct_sidecar),
            "orthokeratology_contamination_active": self.treatment_month.orthokeratology_contamination_active,
            "cessation_stress_test": self.treatment_month.cessation_stress_test,
            "field_provenance_classes_json": _json_text(_statement_class_map(self.field_provenance)),
        }


@dataclass(frozen=True)
class SyntheticEyeDataset:
    eye: EyeLabel
    baseline: SyntheticEyeBaseline
    latent_months: tuple[SyntheticLatentMonthRecord, ...]
    observed_visits: tuple[SyntheticObservedVisitRecord, ...]


@dataclass(frozen=True)
class SyntheticPatientDataset:
    patient_id: str
    pseudonym: str
    sex: str
    baseline_age_years: float
    regime: SyntheticRegime
    scenario_name: str
    child: SyntheticChildSpec
    visit_schedule: tuple[ObservedVisitSpec, ...]
    treatment_path: SyntheticTreatmentPath
    provenance_plan: SyntheticProvenancePlan
    eyes: tuple[SyntheticEyeDataset, ...]
    inference_posture: InferencePosture
    field_provenance: dict[str, SyntheticFieldProvenance]

    def eye_dataset(self, eye: EyeLabel) -> SyntheticEyeDataset:
        for item in self.eyes:
            if item.eye == eye:
                return item
        raise KeyError(f"unknown eye: {eye}")

    def to_json_dict(self) -> dict[str, object]:
        return {
            "baseline_age_years": _float_or_none(self.baseline_age_years),
            "child": self.child.to_json_dict(),
            "eyes": [
                {
                    "baseline": item.baseline.to_json_dict(),
                    "eye": item.eye,
                    "latent_months": [month.to_json_dict() for month in item.latent_months],
                    "observed_visits": [visit.to_json_dict() for visit in item.observed_visits],
                }
                for item in self.eyes
            ],
            "field_provenance": _json_provenance_map(self.field_provenance),
            "inference_posture": self.inference_posture,
            "patient_id": self.patient_id,
            "provenance_plan": self.provenance_plan.to_json_dict(),
            "pseudonym": self.pseudonym,
            "regime": self.regime,
            "scenario_name": self.scenario_name,
            "sex": self.sex,
            "treatment_path": self.treatment_path.to_json_dict(),
            "visit_schedule": [item.to_json_dict() for item in self.visit_schedule],
        }


@dataclass(frozen=True)
class SyntheticDatasetValidationReport:
    checks_passed: dict[ValidationCheckName, bool]
    issues: tuple[str, ...]

    @property
    def passed(self) -> bool:
        return all(self.checks_passed.values())

    def to_json_dict(self) -> dict[str, object]:
        return {
            "checks_passed": dict(self.checks_passed),
            "issues": list(self.issues),
            "passed": self.passed,
        }


@dataclass(frozen=True)
class SyntheticDataset:
    config: SyntheticDatasetConfig
    population_layer: FrozenPopulationLayer
    population: PopulationParams
    field_provenance_catalog: dict[str, SyntheticFieldProvenance]
    patients: tuple[SyntheticPatientDataset, ...]
    validation_report: SyntheticDatasetValidationReport = field(
        default_factory=lambda: SyntheticDatasetValidationReport(
            checks_passed={
                "structural_monotonicity": False,
                "units": False,
                "latent_observed_consistency": False,
                "ortho_k_semantics": False,
                "provenance_semantics": False,
            },
            issues=("validation_not_run",),
        )
    )

    @property
    def profile_name(self) -> str:
        return self.config.profile_name

    def latent_month_rows(self) -> list[dict[str, object]]:
        rows: list[dict[str, object]] = []
        for patient in self.patients:
            for eye in patient.eyes:
                rows.extend(item.to_flat_row() for item in eye.latent_months)
        return rows

    def observed_visit_rows(self) -> list[dict[str, object]]:
        rows: list[dict[str, object]] = []
        for patient in self.patients:
            for eye in patient.eyes:
                rows.extend(item.to_flat_row() for item in eye.observed_visits)
        return rows

    def long_rows(self) -> list[dict[str, object]]:
        return self.latent_month_rows() + self.observed_visit_rows()

    def observed_visit_json_records(self) -> list[dict[str, object]]:
        rows: list[dict[str, object]] = []
        for patient in self.patients:
            for eye in patient.eyes:
                rows.extend(item.to_json_dict() for item in eye.observed_visits)
        return rows

    def summary(self) -> dict[str, object]:
        regime_counts: dict[str, int] = {}
        scenario_counts: dict[str, int] = {}
        support_counts: dict[str, int] = {}
        for patient in self.patients:
            regime_counts[patient.regime] = regime_counts.get(patient.regime, 0) + 1
            scenario_counts[patient.scenario_name] = scenario_counts.get(patient.scenario_name, 0) + 1
            for eye in patient.eyes:
                for visit in eye.observed_visits:
                    status = visit.observation_bundle.observation_result.overall_support_status
                    support_counts[status] = support_counts.get(status, 0) + 1
        return {
            "benchmark_or_demo": self.config.profile_name,
            "cohort_size": len(self.patients),
            "field_provenance_classes": sorted(
                {
                    value.statement_class
                    for value in self.field_provenance_catalog.values()
                }
            ),
            "latent_month_rows": len(self.latent_month_rows()),
            "observed_visit_rows": len(self.observed_visit_rows()),
            "profile_name": self.config.profile_name,
            "regime_counts": regime_counts,
            "scenario_counts": scenario_counts,
            "seed": self.config.seed,
            "support_counts": support_counts,
            "total_months": self.config.total_months,
            "validation_report": self.validation_report.to_json_dict(),
        }


def _merge_field_provenance(
    catalog: dict[str, SyntheticFieldProvenance],
    *keys: str,
) -> dict[str, SyntheticFieldProvenance]:
    return {
        key: catalog[key]
        for key in keys
    }


def _inference_posture(
    *,
    regime: SyntheticRegime,
    eyes: tuple[SyntheticEyeDataset, ...],
) -> InferencePosture:
    if regime in {"A", "B"}:
        return "abstain"
    has_blocked = any(
        visit.observation_bundle.observation_result.overall_support_status == "blocked"
        for eye in eyes
        for visit in eye.observed_visits
    )
    if has_blocked:
        return "abstain"
    has_low_confidence = any(
        visit.observation_bundle.observation_result.overall_support_status == "low_confidence"
        for eye in eyes
        for visit in eye.observed_visits
    )
    if has_low_confidence:
        return "low_confidence"
    return "evaluable"


def _simulate_eye_dataset(
    *,
    eye_baseline: SyntheticEyeBaseline,
    child: SyntheticChildSpec,
    regime: SyntheticRegime,
    scenario_name: str,
    visit_schedule: tuple[ObservedVisitSpec, ...],
    treatment_path: SyntheticTreatmentPath,
    provenance_plan: SyntheticProvenancePlan,
    config: SyntheticDatasetConfig,
    population: PopulationParams,
    field_provenance_catalog: dict[str, SyntheticFieldProvenance],
    rng: Random,
) -> SyntheticEyeDataset:
    baseline_treatment = treatment_path.month(0)
    state = _baseline_state(
        baseline_age_years=child.baseline_age_years,
        eye_baseline=eye_baseline,
        child=child,
        population=population,
        treatment_month=baseline_treatment,
    )

    latent_months: list[SyntheticLatentMonthRecord] = []
    observed_visit_by_month: dict[int, list[SyntheticObservedVisitRecord]] = {}
    for month_index in range(config.total_months + 1):
        age_years = age_years_for_month_offset(child.baseline_age_years, month_index)
        treatment_month = treatment_path.month(month_index)
        latent_se = observe_spherical_equivalent(state, population)
        native_keratometry_D = eye_baseline.keratometry_D_0
        latent_record = SyntheticLatentMonthRecord(
            patient_id=child.patient_id,
            pseudonym=child.pseudonym,
            sex=child.sex,
            eye=eye_baseline.eye,
            regime=regime,
            scenario_name=scenario_name,
            month_index=month_index,
            age_years=age_years,
            baseline_age_years=child.baseline_age_years,
            state=state,
            latent_spherical_equivalent_D=latent_se,
            native_keratometry_D=native_keratometry_D,
            treatment_month=treatment_month,
            al_cr_ratio=_al_cr_ratio(state.axial_length_mm, native_keratometry_D),
            corneal_radius_mm=_corneal_radius_mm(native_keratometry_D),
            oct_sidecar=_oct_sidecar(config.include_choroid_oct_placeholders),
            field_provenance=_merge_field_provenance(
                field_provenance_catalog,
                "child_params",
                "environment_exposure",
                "latent_monthly_state",
                "ortho_k_washout_policy",
                "sidecar_constraints",
                "treatment_path",
            ),
        )
        latent_months.append(latent_record)

        matching_visits = [item for item in visit_schedule if item.month_index == month_index]
        if matching_visits:
            visit_records: list[SyntheticObservedVisitRecord] = []
            for visit_spec in matching_visits:
                bundle = generate_observation_bundle(
                    rng=rng,
                    config=config,
                    plan=provenance_plan,
                    visit_spec=visit_spec,
                    treatment_path=treatment_path,
                    native_keratometry_D=native_keratometry_D,
                    state=state,
                    population=population,
                    field_provenance=field_provenance_catalog,
                )
                result = bundle.observation_result
                visit_records.append(
                    SyntheticObservedVisitRecord(
                        patient_id=child.patient_id,
                        pseudonym=child.pseudonym,
                        sex=child.sex,
                        eye=eye_baseline.eye,
                        regime=regime,
                        scenario_name=scenario_name,
                        visit_spec=visit_spec,
                        age_years=age_years,
                        baseline_age_years=child.baseline_age_years,
                        latent_state=state,
                        latent_spherical_equivalent_D=latent_se,
                        native_keratometry_D=native_keratometry_D,
                        treatment_month=treatment_month,
                        observation_bundle=bundle,
                        al_cr_ratio_native=_al_cr_ratio(state.axial_length_mm, native_keratometry_D),
                        al_cr_ratio_observed=_al_cr_ratio(
                            result.axial_length.observed_value,
                            result.keratometry.observed_value,
                        ),
                        corneal_radius_mm_native=_corneal_radius_mm(native_keratometry_D),
                        corneal_radius_mm_observed=_corneal_radius_mm(result.keratometry.observed_value),
                        oct_sidecar=_oct_sidecar(config.include_choroid_oct_placeholders),
                        field_provenance=_merge_field_provenance(
                            field_provenance_catalog,
                            "device_and_session_metadata",
                            "environment_exposure",
                            "observed_visit_values",
                            "ortho_k_washout_policy",
                            "sidecar_constraints",
                            "treatment_path",
                        ),
                    )
                )
            observed_visit_by_month[month_index] = visit_records

        if month_index == config.total_months:
            break
        state = canonical_step(
            state=state,
            control=treatment_month.control,
            age_years=age_years,
            keratometry_D=native_keratometry_D,
            child=child.child_params,
            population=population,
        )

    observed_visits = tuple(
        visit
        for month_index in sorted(observed_visit_by_month)
        for visit in observed_visit_by_month[month_index]
    )
    return SyntheticEyeDataset(
        eye=eye_baseline.eye,
        baseline=eye_baseline,
        latent_months=tuple(latent_months),
        observed_visits=observed_visits,
    )


def _build_patient(
    *,
    rng: Random,
    patient_index: int,
    config: SyntheticDatasetConfig,
    layer: FrozenPopulationLayer,
    population: PopulationParams,
    field_provenance_catalog: dict[str, SyntheticFieldProvenance],
) -> SyntheticPatientDataset:
    child = generate_child_spec(
        rng=rng,
        patient_index=patient_index,
        config=config,
        layer=layer,
        population=population,
        field_provenance=field_provenance_catalog,
    )
    regime = _select_regime(
        rng=rng,
        config=config,
        patient_index=patient_index,
    )
    scenario_name = _select_scenario(
        rng=rng,
        config=config,
        patient_index=patient_index,
    )
    visit_schedule = generate_visit_schedule(
        rng=rng,
        regime=regime,
        total_months=config.total_months,
        scenario_name=scenario_name,
    )
    treatment_path = generate_treatment_path(
        rng=rng,
        total_months=config.total_months,
        scenario_name=scenario_name,
    )
    provenance_plan = generate_provenance_plan(
        rng=rng,
        config=config,
        patient_id=child.patient_id,
        visit_count=len(visit_schedule),
        patient_index=patient_index,
    )
    eyes = tuple(
        _simulate_eye_dataset(
            eye_baseline=eye_baseline,
            child=child,
            regime=regime,
            scenario_name=scenario_name,
            visit_schedule=visit_schedule,
            treatment_path=treatment_path,
            provenance_plan=provenance_plan,
            config=config,
            population=population,
            field_provenance_catalog=field_provenance_catalog,
            rng=rng,
        )
        for eye_baseline in child.eye_baselines
    )
    return SyntheticPatientDataset(
        patient_id=child.patient_id,
        pseudonym=child.pseudonym,
        sex=child.sex,
        baseline_age_years=child.baseline_age_years,
        regime=regime,
        scenario_name=scenario_name,
        child=child,
        visit_schedule=visit_schedule,
        treatment_path=treatment_path,
        provenance_plan=provenance_plan,
        eyes=eyes,
        inference_posture=_inference_posture(regime=regime, eyes=eyes),
        field_provenance=_merge_field_provenance(
            field_provenance_catalog,
            "baseline_age_years",
            "regime_assignment",
            "treatment_path",
        ),
    )


def _validate_structural_monotonicity(dataset: SyntheticDataset) -> list[str]:
    issues: list[str] = []
    for patient in dataset.patients:
        for eye in patient.eyes:
            for previous, current in zip(eye.latent_months, eye.latent_months[1:]):
                if current.state.axial_length_mm + 1e-12 < previous.state.axial_length_mm:
                    issues.append(
                        f"structural_monotonicity:{patient.patient_id}:{eye.eye}:{previous.month_index}->{current.month_index}"
                    )
    return issues


def _validate_units(dataset: SyntheticDataset) -> list[str]:
    issues: list[str] = []
    for patient in dataset.patients:
        if not dataset.config.age_min_years <= patient.baseline_age_years <= dataset.config.operational_age_upper_bound:
            issues.append(f"baseline_age_window:{patient.patient_id}")
        for eye in patient.eyes:
            if eye.baseline.keratometry_D_0 <= 0.0:
                issues.append(f"keratometry_units:{patient.patient_id}:{eye.eye}")
            if eye.baseline.axial_length_mm_0 <= 0.0:
                issues.append(f"axial_length_units:{patient.patient_id}:{eye.eye}")
            for month in eye.latent_months:
                expected_age = age_years_for_month_offset(patient.baseline_age_years, month.month_index)
                if abs(month.age_years - expected_age) > 1e-9:
                    issues.append(f"monthly_age_grid:{patient.patient_id}:{eye.eye}:{month.month_index}")
                if month.state.axial_length_mm <= 0.0:
                    issues.append(f"latent_axial_nonpositive:{patient.patient_id}:{eye.eye}:{month.month_index}")
                if month.native_keratometry_D <= 0.0:
                    issues.append(f"latent_keratometry_nonpositive:{patient.patient_id}:{eye.eye}:{month.month_index}")
                if month.al_cr_ratio is not None and month.al_cr_ratio <= 0.0:
                    issues.append(f"al_cr_nonpositive:{patient.patient_id}:{eye.eye}:{month.month_index}")
        child = patient.child.child_params
        if child.mu0_mm_per_month < 0.0:
            issues.append(f"mu0_negative:{patient.patient_id}")
        if child.q_eff_per_month <= 0.0:
            issues.append(f"q_eff_nonpositive:{patient.patient_id}")
        if child.response_gain_mm_per_month < 0.0:
            issues.append(f"xi_negative:{patient.patient_id}")
    return issues


def _validate_latent_observed_consistency(dataset: SyntheticDataset) -> list[str]:
    issues: list[str] = []
    for patient in dataset.patients:
        for eye in patient.eyes:
            for visit in eye.observed_visits:
                result = visit.observation_bundle.observation_result
                provenance = visit.observation_bundle.observation_provenance
                if result.axial_length.observed_value is not None:
                    expected = visit.latent_state.axial_length_mm + provenance.device_axial_length_bias_mm
                    if abs(result.axial_length.observed_value - expected) > 1e-9:
                        issues.append(
                            f"axial_observation_mismatch:{patient.patient_id}:{eye.eye}:{visit.visit_spec.visit_index}"
                        )
                if result.spherical_equivalent.observed_value is not None:
                    expected = visit.latent_spherical_equivalent_D + provenance.refractive_bias_D
                    if abs(result.spherical_equivalent.observed_value - expected) > 1e-9:
                        issues.append(
                            f"ser_observation_mismatch:{patient.patient_id}:{eye.eye}:{visit.visit_spec.visit_index}"
                        )
                if result.keratometry.observed_value is not None:
                    measured = visit.observation_bundle.measured_keratometry_input_D
                    if measured is None:
                        issues.append(
                            f"keratometry_observed_without_input:{patient.patient_id}:{eye.eye}:{visit.visit_spec.visit_index}"
                        )
                    else:
                        expected = measured + provenance.keratometry_bias_D
                        if abs(result.keratometry.observed_value - expected) > 1e-9:
                            issues.append(
                                f"k_observation_mismatch:{patient.patient_id}:{eye.eye}:{visit.visit_spec.visit_index}"
                            )
    return issues


def _validate_ortho_k_semantics(dataset: SyntheticDataset) -> list[str]:
    issues: list[str] = []
    for patient in dataset.patients:
        for eye in patient.eyes:
            for visit in eye.observed_visits:
                result = visit.observation_bundle.observation_result
                policy = visit.observation_bundle.ortho_k_policy
                if policy.phase in {"on_treatment", "early_washout", "unresolved_washout"}:
                    if result.spherical_equivalent.observation_class != "SER_ORTHO_K_CONTAMINATED":
                        issues.append(
                            f"ortho_k_ser_class:{patient.patient_id}:{eye.eye}:{visit.visit_spec.visit_index}"
                        )
                    if result.spherical_equivalent.fit_value is not None:
                        issues.append(
                            f"ortho_k_ser_fit_leak:{patient.patient_id}:{eye.eye}:{visit.visit_spec.visit_index}"
                        )
                    if result.keratometry.fit_value is not None:
                        issues.append(
                            f"ortho_k_k_fit_leak:{patient.patient_id}:{eye.eye}:{visit.visit_spec.visit_index}"
                        )
                if visit.treatment_month.orthokeratology_contamination_active and not visit.observation_bundle.observation_provenance.orthokeratology_current_or_recent:
                    issues.append(
                        f"ortho_k_contamination_without_recent_use:{patient.patient_id}:{eye.eye}:{visit.visit_spec.visit_index}"
                    )
    return issues


def _validate_provenance_semantics(dataset: SyntheticDataset) -> list[str]:
    issues: list[str] = []
    for patient in dataset.patients:
        for eye in patient.eyes:
            for visit in eye.observed_visits:
                result = visit.observation_bundle.observation_result
                provenance = visit.observation_bundle.observation_provenance
                if (
                    visit.observation_bundle.provenance_plan.device_case == "same_device"
                    and not provenance.session_metadata.software_changed_since_previous_visit
                    and result.axial_length.observation_class != "AL_CANONICAL_SAME_DEVICE"
                    and provenance.axial_length_observable
                ):
                    issues.append(
                        f"same_device_al_not_canonical:{patient.patient_id}:{eye.eye}:{visit.visit_spec.visit_index}"
                    )
                if (
                    visit.observation_bundle.provenance_plan.device_case == "mixed_unharmonized"
                    and provenance.axial_length_observable
                    and result.axial_length.support_status != "blocked"
                ):
                    issues.append(
                        f"mixed_unharmonized_not_blocked:{patient.patient_id}:{eye.eye}:{visit.visit_spec.visit_index}"
                    )
                if (
                    provenance.cycloplegia_status != "complete"
                    and provenance.spherical_equivalent_observable
                    and visit.observation_bundle.ortho_k_policy.can_use_ser_as_native
                    and result.spherical_equivalent.observation_class == "SER_CYCLO_CANONICAL"
                ):
                    issues.append(
                        f"noncyclo_leaked_as_canonical:{patient.patient_id}:{eye.eye}:{visit.visit_spec.visit_index}"
                    )
                for item in visit.field_provenance.values():
                    if item.statement_class not in _ALLOWED_PROVENANCE_CLASSES:
                        issues.append(
                            f"invalid_statement_class:{patient.patient_id}:{eye.eye}:{visit.visit_spec.visit_index}:{item.field_name}"
                        )
    return issues


def validate_synthetic_dataset(dataset: SyntheticDataset) -> SyntheticDatasetValidationReport:
    issues: list[str] = []
    by_check: dict[ValidationCheckName, list[str]] = {
        "structural_monotonicity": _validate_structural_monotonicity(dataset),
        "units": _validate_units(dataset),
        "latent_observed_consistency": _validate_latent_observed_consistency(dataset),
        "ortho_k_semantics": _validate_ortho_k_semantics(dataset),
        "provenance_semantics": _validate_provenance_semantics(dataset),
    }
    checks_passed: dict[ValidationCheckName, bool] = {}
    for key, check_issues in by_check.items():
        checks_passed[key] = len(check_issues) == 0
        issues.extend(check_issues)
    return SyntheticDatasetValidationReport(
        checks_passed=checks_passed,
        issues=tuple(sorted(issues)),
    )


def build_synthetic_dataset(config: SyntheticDatasetConfig) -> SyntheticDataset:
    rng = Random(config.seed)
    field_catalog = field_provenance_catalog_v1()
    layer, population = _population_with_beta_c_library(config.beta_c_library_key)
    patients = tuple(
        _build_patient(
            rng=rng,
            patient_index=patient_index,
            config=config,
            layer=layer,
            population=population,
            field_provenance_catalog=field_catalog,
        )
        for patient_index in range(config.cohort_size)
    )
    dataset = SyntheticDataset(
        config=config,
        population_layer=layer,
        population=population,
        field_provenance_catalog=field_catalog,
        patients=patients,
    )
    return replace(dataset, validation_report=validate_synthetic_dataset(dataset))


def build_demo_synthetic_dataset(seed: int = 101) -> SyntheticDataset:
    from myopia_twin.synthetic.priors import demo_dataset_config

    return build_synthetic_dataset(demo_dataset_config(seed=seed))


def build_benchmark_synthetic_dataset(seed: int = 202) -> SyntheticDataset:
    from myopia_twin.synthetic.priors import benchmark_dataset_config

    return build_synthetic_dataset(benchmark_dataset_config(seed=seed))


def build_happy_path_demo_synthetic_dataset(seed: int = 303) -> SyntheticDataset:
    from myopia_twin.synthetic.priors import happy_path_demo_dataset_config

    return build_synthetic_dataset(happy_path_demo_dataset_config(seed=seed))


def build_default_synthetic_dataset_suite() -> dict[str, SyntheticDataset]:
    return {
        "demo": build_demo_synthetic_dataset(),
        "benchmark": build_benchmark_synthetic_dataset(),
    }
