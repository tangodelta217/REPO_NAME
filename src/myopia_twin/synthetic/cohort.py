from __future__ import annotations

from dataclasses import dataclass, replace
from random import Random
from typing import Literal

from myopia_twin.control.exposure import treatment_to_control_vector
from myopia_twin.domain.types import EyeLabel, TreatmentClass
from myopia_twin.model.minimal import (
    ChildParams,
    ControlVector,
    MinimalState,
    canonical_step,
    emmetropic_axial_length,
    initialize_state,
    non_axial_reference_D,
    observe_spherical_equivalent,
    PopulationParams,
)
from myopia_twin.model.symbols import horizon_month_start_ages
from myopia_twin.population.frozen import (
    FrozenPopulationLayer,
    frozen_population_layer_v1,
)

SyntheticTreatmentPattern = Literal["stable", "switch"]
SyntheticSex = Literal["female", "male", "other", "unknown"]


@dataclass(frozen=True)
class SyntheticVisit:
    visit_index: int
    months_from_baseline: int
    age_years: float
    treatment_class: TreatmentClass
    adherence_effective: float
    adherence_known: bool
    control: ControlVector
    keratometry_D: float
    state: MinimalState
    observed_axial_length_mm: float
    observed_spherical_equivalent_D: float
    observed_keratometry_D: float


@dataclass(frozen=True)
class SyntheticEyeSeries:
    eye: EyeLabel
    visits: tuple[SyntheticVisit, ...]


@dataclass(frozen=True)
class SyntheticPatient:
    patient_id: str
    sex: SyntheticSex | None
    baseline_age_years: float
    visit_interval_months: int
    treatment_pattern: SyntheticTreatmentPattern
    switch_visit_index: int | None
    child_params: ChildParams
    eyes: tuple[SyntheticEyeSeries, ...]

    def eye_series(self, eye: EyeLabel) -> SyntheticEyeSeries:
        for series in self.eyes:
            if series.eye == eye:
                return series
        raise KeyError(f"unknown eye label: {eye}")


@dataclass(frozen=True)
class SyntheticCohort:
    seed: int
    beta_c_library_key: str
    total_visits: int
    visit_interval_months: int
    population_layer: FrozenPopulationLayer
    patients: tuple[SyntheticPatient, ...]


def _dot(a: tuple[float, ...], b: tuple[float, ...]) -> float:
    return sum(x * y for x, y in zip(a, b))


def population_with_beta_c_library(beta_c_library_key: str) -> tuple[FrozenPopulationLayer, PopulationParams]:
    layer = frozen_population_layer_v1()
    if beta_c_library_key not in layer.beta_C_sensitivity_library:
        valid = ", ".join(sorted(layer.beta_C_sensitivity_library))
        raise ValueError(f"unknown beta_C sensitivity library '{beta_c_library_key}'. valid: {valid}")
    population = replace(
        layer.nominal_population,
        beta_C_signature=layer.beta_C_sensitivity_library[beta_c_library_key],
    )
    return layer, population


def _sample_child_params(rng: Random, baseline_age_years: float, layer: FrozenPopulationLayer) -> ChildParams:
    box = layer.child_parameter_box
    return ChildParams(
        mu0_mm_per_month=rng.uniform(box.mu0_min_mm_per_month, box.mu0_max_mm_per_month),
        q_eff_per_month=rng.uniform(box.q_eff_min_per_month, box.q_eff_max_per_month),
        response_gain_mm_per_month=rng.uniform(
            box.response_gain_min_mm_per_month,
            box.response_gain_max_mm_per_month,
        ),
        age0_years=baseline_age_years,
    )


def _sample_treatment_schedule(
    rng: Random,
    total_visits: int,
    treatment_pattern: SyntheticTreatmentPattern,
    switch_visit_index: int | None,
    treatment_pool: tuple[TreatmentClass, ...],
) -> tuple[TreatmentClass, ...]:
    if total_visits < 1:
        raise ValueError("total_visits must be positive")
    first = treatment_pool[rng.randrange(len(treatment_pool))]
    if treatment_pattern == "stable":
        return tuple(first for _ in range(total_visits))
    effective_switch = switch_visit_index
    if effective_switch is None:
        effective_switch = max(1, total_visits // 2)
    effective_switch = max(1, min(effective_switch, total_visits - 1))
    candidates = [item for item in treatment_pool if item != first]
    second = candidates[rng.randrange(len(candidates))]
    return tuple(first if idx < effective_switch else second for idx in range(total_visits))


def _sample_initial_state(
    rng: Random,
    age_years: float,
    keratometry_D: float,
    child: ChildParams,
    population: PopulationParams,
    control: ControlVector,
    eye_offset_mm: float,
) -> MinimalState:
    l_em = emmetropic_axial_length(age_years, population.reference)
    axial_length_mm = l_em + rng.uniform(0.10, 1.10) + eye_offset_mm
    refractive_reference = non_axial_reference_D(age_years, keratometry_D, population)
    refractive_offset_D = refractive_reference + rng.uniform(-0.50, 0.50)
    inhibition_mm_per_month = child.q_eff_per_month * (axial_length_mm - l_em) + child.response_gain_mm_per_month * _dot(
        population.beta_C_signature,
        control.as_tuple(),
    )
    return MinimalState(
        axial_length_mm=axial_length_mm,
        inhibition_mm_per_month=inhibition_mm_per_month,
        refractive_offset_D=refractive_offset_D,
    )


def _observed_value(rng: Random, value: float, stdev: float) -> float:
    if stdev <= 0.0:
        return value
    return value + rng.gauss(0.0, stdev)


def _simulate_eye_series(
    eye: EyeLabel,
    baseline_age_years: float,
    visit_interval_months: int,
    total_visits: int,
    schedule: tuple[TreatmentClass, ...],
    adherence_effective: float,
    adherence_known: bool,
    child: ChildParams,
    population: PopulationParams,
    rng: Random,
    measurement_noise_al_mm: float,
    measurement_noise_se_D: float,
    measurement_noise_keratometry_D: float,
) -> SyntheticEyeSeries:
    keratometry_D = population.reference.keratometry_reference_D + rng.uniform(-0.75, 0.75)
    eye_offset_mm = -0.05 if eye == "OD" else 0.05
    baseline_control = treatment_to_control_vector(schedule[0], adherence_effective)
    baseline_state = _sample_initial_state(
        rng=rng,
        age_years=baseline_age_years,
        keratometry_D=keratometry_D,
        child=child,
        population=population,
        control=baseline_control,
        eye_offset_mm=eye_offset_mm,
    )

    visits: list[SyntheticVisit] = []
    state = baseline_state
    for visit_index in range(total_visits):
        months_from_baseline = visit_index * visit_interval_months
        age_years = baseline_age_years + months_from_baseline / 12.0
        treatment_class = schedule[visit_index]
        control = treatment_to_control_vector(treatment_class, adherence_effective)
        true_se = observe_spherical_equivalent(state, population)
        visits.append(
            SyntheticVisit(
                visit_index=visit_index,
                months_from_baseline=months_from_baseline,
                age_years=age_years,
                treatment_class=treatment_class,
                adherence_effective=adherence_effective,
                adherence_known=adherence_known,
                control=control,
                keratometry_D=keratometry_D,
                state=state,
                observed_axial_length_mm=_observed_value(
                    rng,
                    state.axial_length_mm,
                    measurement_noise_al_mm,
                ),
                observed_spherical_equivalent_D=_observed_value(
                    rng,
                    true_se,
                    measurement_noise_se_D,
                ),
                observed_keratometry_D=_observed_value(
                    rng,
                    keratometry_D,
                    measurement_noise_keratometry_D,
                ),
            )
        )
        if visit_index == total_visits - 1:
            break
        next_state = state
        for current_age_years in horizon_month_start_ages(age_years, visit_interval_months):
            next_state = canonical_step(
                state=next_state,
                control=control,
                age_years=current_age_years,
                keratometry_D=keratometry_D,
                child=child,
                population=population,
            )
        state = next_state
    return SyntheticEyeSeries(eye=eye, visits=tuple(visits))


def generate_synthetic_cohort(
    cohort_size: int,
    seed: int = 0,
    total_visits: int = 6,
    visit_interval_months: int = 1,
    treatment_pattern: SyntheticTreatmentPattern = "stable",
    adherence_known: bool = True,
    include_sex: bool = True,
    beta_c_library_key: str = "class_agnostic_default",
    switch_visit_index: int | None = None,
    measurement_noise_al_mm: float = 0.0,
    measurement_noise_se_D: float = 0.0,
    measurement_noise_keratometry_D: float = 0.0,
    treatment_pool: tuple[TreatmentClass, ...] = (
        "observation",
        "atropine",
        "myopia_control_spectacles",
        "multifocal_soft_cl",
        "orthokeratology",
    ),
) -> SyntheticCohort:
    if cohort_size < 1:
        raise ValueError("cohort_size must be positive")
    if total_visits < 2:
        raise ValueError("total_visits must be at least 2")
    if visit_interval_months < 1:
        raise ValueError("visit_interval_months must be at least 1")

    rng = Random(seed)
    layer, population = population_with_beta_c_library(beta_c_library_key)
    followup_years = ((total_visits - 1) * visit_interval_months) / 12.0
    max_baseline_age = min(
        population.reference.age_max_years - followup_years,
        population.reference.age_max_years,
    )
    if max_baseline_age <= population.reference.age_min_years:
        raise ValueError("visit schedule exceeds the valid age range of the frozen population layer")

    patients: list[SyntheticPatient] = []
    sex_pool: tuple[SyntheticSex, ...] = ("female", "male", "other", "unknown")
    for patient_index in range(cohort_size):
        baseline_age_years = rng.uniform(population.reference.age_min_years, max_baseline_age)
        child = _sample_child_params(rng, baseline_age_years, layer)
        schedule = _sample_treatment_schedule(
            rng=rng,
            total_visits=total_visits,
            treatment_pattern=treatment_pattern,
            switch_visit_index=switch_visit_index,
            treatment_pool=treatment_pool,
        )
        adherence_effective = rng.uniform(0.45, 1.00)
        sex: SyntheticSex | None = sex_pool[rng.randrange(len(sex_pool))] if include_sex else None
        eyes = (
            _simulate_eye_series(
                eye="OD",
                baseline_age_years=baseline_age_years,
                visit_interval_months=visit_interval_months,
                total_visits=total_visits,
                schedule=schedule,
                adherence_effective=adherence_effective,
                adherence_known=adherence_known,
                child=child,
                population=population,
                rng=rng,
                measurement_noise_al_mm=measurement_noise_al_mm,
                measurement_noise_se_D=measurement_noise_se_D,
                measurement_noise_keratometry_D=measurement_noise_keratometry_D,
            ),
            _simulate_eye_series(
                eye="OS",
                baseline_age_years=baseline_age_years,
                visit_interval_months=visit_interval_months,
                total_visits=total_visits,
                schedule=schedule,
                adherence_effective=adherence_effective,
                adherence_known=adherence_known,
                child=child,
                population=population,
                rng=rng,
                measurement_noise_al_mm=measurement_noise_al_mm,
                measurement_noise_se_D=measurement_noise_se_D,
                measurement_noise_keratometry_D=measurement_noise_keratometry_D,
            ),
        )
        patients.append(
            SyntheticPatient(
                patient_id=f"synthetic-{patient_index + 1:04d}",
                sex=sex,
                baseline_age_years=baseline_age_years,
                visit_interval_months=visit_interval_months,
                treatment_pattern=treatment_pattern,
                switch_visit_index=switch_visit_index,
                child_params=child,
                eyes=eyes,
            )
        )
    return SyntheticCohort(
        seed=seed,
        beta_c_library_key=beta_c_library_key,
        total_visits=total_visits,
        visit_interval_months=visit_interval_months,
        population_layer=layer,
        patients=tuple(patients),
    )
