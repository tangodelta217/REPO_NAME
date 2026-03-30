from __future__ import annotations

from dataclasses import dataclass
from random import Random
from typing import Literal

from myopia_twin.model.minimal import MinimalState, PopulationParams
from myopia_twin.observation import (
    ObservationDeviceMetadata,
    ObservationOperator,
    ObservationOperatorResult,
    ObservationProvenance,
    ObservationSessionMetadata,
)
from myopia_twin.ortho_k import OrthoKPolicyAssessment, evaluate_ortho_k_policy
from myopia_twin.synthetic.priors import SyntheticDatasetConfig, SyntheticFieldProvenance
from myopia_twin.synthetic.treatment_paths import SyntheticTreatmentPath
from myopia_twin.synthetic.visit_schedule import ObservedVisitSpec

SyntheticDeviceCase = Literal["same_device", "mixed_harmonized", "mixed_unharmonized"]


@dataclass(frozen=True)
class SyntheticProvenancePlan:
    patient_id: str
    device_case: SyntheticDeviceCase
    operator_code: str
    software_change_visit_indices: tuple[int, ...]
    noncanonical_visit_indices: tuple[int, ...]

    def to_json_dict(self) -> dict[str, object]:
        return {
            "device_case": self.device_case,
            "noncanonical_visit_indices": list(self.noncanonical_visit_indices),
            "operator_code": self.operator_code,
            "patient_id": self.patient_id,
            "software_change_visit_indices": list(self.software_change_visit_indices),
        }


@dataclass(frozen=True)
class SyntheticObservationBundle:
    provenance_plan: SyntheticProvenancePlan
    observation_provenance: ObservationProvenance
    observation_result: ObservationOperatorResult
    ortho_k_policy: OrthoKPolicyAssessment
    measured_keratometry_input_D: float | None
    environment_context: dict[str, str | None]
    field_provenance: dict[str, SyntheticFieldProvenance]

    def to_json_dict(self) -> dict[str, object]:
        return {
            "environment_context": dict(self.environment_context),
            "field_provenance": {
                key: value.to_json_dict() for key, value in self.field_provenance.items()
            },
            "measured_keratometry_input_D": self.measured_keratometry_input_D,
            "observation_provenance": self.observation_provenance.to_json_dict(),
            "observation_result": self.observation_result.to_json_dict(),
            "ortho_k_policy": self.ortho_k_policy.to_json_dict(),
            "provenance_plan": self.provenance_plan.to_json_dict(),
        }


def environment_context_from_exposure(exposure: float) -> dict[str, str | None]:
    if exposure >= 0.66:
        return {
            "outdoor_time_band": "high",
            "near_work_band": "low",
            "light_exposure_context": "daylight_enriched",
            "school_intensity_proxy": "balanced",
        }
    if exposure >= 0.33:
        return {
            "outdoor_time_band": "medium",
            "near_work_band": "medium",
            "light_exposure_context": "mixed",
            "school_intensity_proxy": "standard",
        }
    return {
        "outdoor_time_band": "low",
        "near_work_band": "high",
        "light_exposure_context": "indoor_heavy",
        "school_intensity_proxy": "intense",
    }


def generate_provenance_plan(
    *,
    rng: Random,
    config: SyntheticDatasetConfig,
    patient_id: str,
    visit_count: int,
    patient_index: int,
) -> SyntheticProvenancePlan:
    if config.profile_name == "demo":
        device_case = (
            "same_device",
            "mixed_harmonized",
            "same_device",
            "mixed_unharmonized",
            "same_device",
            "mixed_harmonized",
        )[patient_index % 6]
    else:
        draw = rng.random()
        same_device_cutoff = config.same_device_rate
        mixed_harmonized_cutoff = same_device_cutoff + config.mixed_device_rate
        mixed_unharmonized_cutoff = mixed_harmonized_cutoff + config.mixed_unharmonized_rate
        if draw < same_device_cutoff:
            device_case = "same_device"
        elif draw < mixed_harmonized_cutoff:
            device_case = "mixed_harmonized"
        elif draw < mixed_unharmonized_cutoff:
            device_case = "mixed_unharmonized"
        else:
            device_case = "same_device"
    software_change_visit_indices = ()
    if visit_count > 2 and rng.random() < config.software_change_rate:
        software_change_visit_indices = (rng.randrange(1, visit_count),)
    noncanonical_visit_indices: tuple[int, ...] = ()
    if visit_count > 1 and rng.random() < config.noncanonical_refraction_rate:
        noncanonical_visit_indices = (rng.randrange(1, visit_count),)
    return SyntheticProvenancePlan(
        patient_id=patient_id,
        device_case=device_case,
        operator_code=f"OP-{100 + patient_index:03d}",
        software_change_visit_indices=software_change_visit_indices,
        noncanonical_visit_indices=noncanonical_visit_indices,
    )


def _ortho_k_status_for_month(
    *,
    treatment_path: SyntheticTreatmentPath,
    month_index: int,
) -> tuple[bool, bool, str, float | None, str]:
    months = treatment_path.months[: month_index + 1]
    last_ortho_k_month = None
    for item in reversed(months):
        if item.treatment_class == "orthokeratology":
            last_ortho_k_month = item.month_index
            break
    on_treatment = treatment_path.month(month_index).treatment_class == "orthokeratology"
    if last_ortho_k_month is None:
        return False, False, "not_applicable", None, "none"
    if on_treatment:
        return True, True, "incomplete", 0.0, "present"

    months_since_last = month_index - last_ortho_k_month
    if treatment_path.scenario_name == "stabilized_post_ortho_k" and months_since_last >= 3:
        return True, False, "complete", 96.0, "none"
    if treatment_path.scenario_name == "ortho_k_recent_washout":
        if months_since_last <= 3:
            return True, False, "incomplete", 24.0, "possible"
        return True, False, "unknown", None, "unknown"
    return True, False, "unknown", None, "unknown"


def _measured_keratometry_input_D(
    native_keratometry_D: float,
    ortho_k_policy: OrthoKPolicyAssessment,
) -> float:
    if ortho_k_policy.phase == "on_treatment":
        return native_keratometry_D - 1.75
    if ortho_k_policy.phase in {"early_washout", "unresolved_washout"}:
        return native_keratometry_D - 0.75
    return native_keratometry_D


def _device_metadata_entries(
    *,
    plan: SyntheticProvenancePlan,
    visit_spec: ObservedVisitSpec,
) -> tuple[ObservationDeviceMetadata, ...]:
    if plan.device_case == "same_device":
        harmonization = "canonical_same_stack"
        family_suffix = "A"
    elif plan.device_case == "mixed_harmonized":
        harmonization = "harmonized_cross_stack"
        family_suffix = "B"
    else:
        harmonization = "mixed_unharmonized"
        family_suffix = "C"
    software_version = "1.0.0"
    if visit_spec.visit_index in plan.software_change_visit_indices:
        software_version = "1.1.0"
    visit_marker = f"{family_suffix}-{visit_spec.visit_index + 1:02d}"
    return (
        ObservationDeviceMetadata(
            device_role="axial_length",
            manufacturer=f"DemoAXL-{family_suffix}",
            model=f"AXL-{family_suffix}",
            software_version=software_version,
            site_device_id=f"AXL-{visit_marker}",
            operator_code=plan.operator_code,
            measurement_order=1,
            time_of_day_local="09:00",
            harmonization_status=harmonization,
            same_hardware_as_previous_visit=visit_spec.visit_index > 0 and plan.device_case == "same_device",
            same_software_as_previous_visit=visit_spec.visit_index not in plan.software_change_visit_indices,
        ),
        ObservationDeviceMetadata(
            device_role="refraction",
            manufacturer=f"DemoREF-{family_suffix}",
            model=f"REF-{family_suffix}",
            software_version=software_version,
            site_device_id=f"REF-{visit_marker}",
            operator_code=plan.operator_code,
            measurement_order=2,
            time_of_day_local="09:10",
            harmonization_status=harmonization,
            same_hardware_as_previous_visit=visit_spec.visit_index > 0 and plan.device_case == "same_device",
            same_software_as_previous_visit=visit_spec.visit_index not in plan.software_change_visit_indices,
        ),
        ObservationDeviceMetadata(
            device_role="keratometry",
            manufacturer=f"DemoKER-{family_suffix}",
            model=f"KER-{family_suffix}",
            software_version=software_version,
            site_device_id=f"KER-{visit_marker}",
            operator_code=plan.operator_code,
            measurement_order=3,
            time_of_day_local="09:20",
            harmonization_status=harmonization,
            same_hardware_as_previous_visit=visit_spec.visit_index > 0 and plan.device_case == "same_device",
            same_software_as_previous_visit=visit_spec.visit_index not in plan.software_change_visit_indices,
        ),
    )


def _measurement_biases(
    *,
    rng: Random,
    device_case: SyntheticDeviceCase,
) -> tuple[float, float, float]:
    if device_case == "same_device":
        return 0.0, 0.0, 0.0
    if device_case == "mixed_harmonized":
        return (
            rng.uniform(-0.02, 0.02),
            rng.uniform(-0.25, 0.25),
            rng.uniform(-0.10, 0.10),
        )
    return (
        rng.uniform(-0.05, 0.05),
        rng.uniform(-0.50, 0.50),
        rng.uniform(-0.30, 0.30),
    )


def generate_observation_bundle(
    *,
    rng: Random,
    config: SyntheticDatasetConfig,
    plan: SyntheticProvenancePlan,
    visit_spec: ObservedVisitSpec,
    treatment_path: SyntheticTreatmentPath,
    native_keratometry_D: float,
    state: MinimalState,
    population: PopulationParams,
    field_provenance: dict[str, SyntheticFieldProvenance],
) -> SyntheticObservationBundle:
    treatment_month = treatment_path.month(visit_spec.month_index)
    current_or_recent_use, on_treatment, washout_status, washout_hours, contamination_status = _ortho_k_status_for_month(
        treatment_path=treatment_path,
        month_index=visit_spec.month_index,
    )
    ortho_k_policy = evaluate_ortho_k_policy(
        current_or_recent_use=current_or_recent_use,
        orthokeratology_on_treatment=on_treatment,
        washout_status=washout_status,  # type: ignore[arg-type]
        washout_hours=washout_hours,
        optical_contamination_status=contamination_status,  # type: ignore[arg-type]
    )
    measured_keratometry_D = (
        None
        if not visit_spec.keratometry_observed
        else _measured_keratometry_input_D(native_keratometry_D, ortho_k_policy)
    )

    cycloplegia_status = "complete"
    refraction_class = "canonical"
    if visit_spec.visit_index in plan.noncanonical_visit_indices or rng.random() < config.partial_cycloplegia_rate:
        cycloplegia_status = "partial"
        refraction_class = "noncanonical"

    device_bias_al_mm, refractive_bias_D, keratometry_bias_D = _measurement_biases(
        rng=rng,
        device_case=plan.device_case,
    )
    provenance = ObservationProvenance(
        protocol_id=("canonical_protocol" if refraction_class == "canonical" else "noncanonical_protocol"),
        refraction_class=refraction_class,  # type: ignore[arg-type]
        cycloplegia_status=cycloplegia_status,  # type: ignore[arg-type]
        orthokeratology_current_or_recent=current_or_recent_use,
        orthokeratology_on_treatment=on_treatment,
        washout_status=washout_status,  # type: ignore[arg-type]
        washout_hours=washout_hours,
        optical_contamination_status=contamination_status,  # type: ignore[arg-type]
        session_metadata=ObservationSessionMetadata(
            mixed_device_with_previous_visits=plan.device_case != "same_device" and visit_spec.visit_index > 0,
            software_changed_since_previous_visit=visit_spec.visit_index in plan.software_change_visit_indices,
        ),
        device_metadata=_device_metadata_entries(plan=plan, visit_spec=visit_spec),
        axial_length_observable=visit_spec.axial_length_observed,
        spherical_equivalent_observable=visit_spec.spherical_equivalent_observed,
        keratometry_observable=visit_spec.keratometry_observed,
        device_axial_length_bias_mm=device_bias_al_mm,
        refractive_bias_D=refractive_bias_D,
        keratometry_bias_D=keratometry_bias_D,
    )
    observation_result = ObservationOperator(provenance)(
        state,
        population,
        keratometry_D=measured_keratometry_D,
    )
    return SyntheticObservationBundle(
        provenance_plan=plan,
        observation_provenance=provenance,
        observation_result=observation_result,
        ortho_k_policy=ortho_k_policy,
        measured_keratometry_input_D=measured_keratometry_D,
        environment_context=environment_context_from_exposure(treatment_month.environment_exposure),
        field_provenance={
            key: value
            for key, value in field_provenance.items()
            if key in {
                "device_and_session_metadata",
                "environment_exposure",
                "observed_visit_values",
                "ortho_k_washout_policy",
            }
        },
    )
