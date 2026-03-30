from __future__ import annotations

from dataclasses import dataclass, replace
from math import inf
from statistics import fmean
from typing import Literal

from myopia_twin.domain.types import EyeLabel
from myopia_twin.experiments.counterfactual import (
    DEFAULT_COUNTERFACTUAL_STRATEGIES,
    pairwise_ranking_agreement,
    run_counterfactual_scenarios,
)
from myopia_twin.inference.reduced_model import infer_q_eff_from_three_errors
from myopia_twin.model.minimal import (
    ChildParameterBox,
    ChildParams,
    canonical_step,
    ControlVector,
    MinimalState,
    PopulationParams,
    emmetropic_axial_length,
    initialize_state,
    observe_spherical_equivalent,
)
from myopia_twin.model.symbols import horizon_month_start_ages
from myopia_twin.population.frozen import nominal_child_params_v1
from myopia_twin.synthetic.cohort import (
    SyntheticPatient,
    SyntheticTreatmentPattern,
    SyntheticVisit,
    generate_synthetic_cohort,
    treatment_to_control_vector,
)

Regime = Literal["A", "B", "C", "D"]

FROZEN_PARAMETERS: tuple[str, ...] = (
    "gamma_L_D_per_mm",
    "rho_C",
    "rho_N",
    "lambda_mu_per_year",
    "optical_nuisance_scale_D",
    "L_em(age)",
    "g_em(age)",
    "SE_em(age)",
    "n_ref(age,K)",
    "beta_C_signature",
    "beta_N_signature",
)


@dataclass(frozen=True)
class ExperimentCell:
    regime: Regime
    observed_visits: int
    treatment_pattern: SyntheticTreatmentPattern
    adherence_known: bool


@dataclass(frozen=True)
class PatientExperimentResult:
    patient_id: str
    regime: Regime
    observed_visits: int
    estimated_parameters: tuple[str, ...]
    parameter_recovery_error: float
    al_forecast_mae_mm: float
    se_forecast_mae_D: float
    ranking_stability: float
    low_confidence_flags: tuple[str, ...]
    true_counterfactual_final_axial_length_mm: dict[str, float]
    estimated_counterfactual_final_axial_length_mm: dict[str, float]


@dataclass(frozen=True)
class ExperimentSummary:
    regime: Regime
    observed_visits: int
    treatment_pattern: SyntheticTreatmentPattern
    adherence_known: bool
    cohort_size: int
    beta_c_library_key: str
    parameter_recovery_error: float
    al_forecast_mae_mm: float
    se_forecast_mae_D: float
    ranking_stability: float
    low_confidence_rate: float
    low_confidence_flags: dict[str, int]
    estimated_parameters: tuple[str, ...]
    frozen_parameters: tuple[str, ...]

    def to_row(self) -> dict[str, object]:
        flags = ";".join(f"{name}:{count}" for name, count in sorted(self.low_confidence_flags.items()))
        return {
            "regime": self.regime,
            "observed_visits": self.observed_visits,
            "treatment_pattern": self.treatment_pattern,
            "adherence_known": self.adherence_known,
            "cohort_size": self.cohort_size,
            "beta_c_library_key": self.beta_c_library_key,
            "parameter_recovery_error": round(self.parameter_recovery_error, 6),
            "al_forecast_mae_mm": round(self.al_forecast_mae_mm, 6),
            "se_forecast_mae_D": round(self.se_forecast_mae_D, 6),
            "ranking_stability": round(self.ranking_stability, 6),
            "low_confidence_rate": round(self.low_confidence_rate, 6),
            "low_confidence_flags": flags,
            "estimated_parameters": ",".join(self.estimated_parameters),
            "frozen_parameters": ",".join(self.frozen_parameters),
        }


@dataclass(frozen=True)
class _FitResult:
    estimated_child: ChildParams
    estimated_parameters: tuple[str, ...]
    predicted_states: dict[EyeLabel, tuple[MinimalState, ...]]
    fit_loss: float
    low_confidence_flags: tuple[str, ...]


def build_paper2_matrix() -> tuple[ExperimentCell, ...]:
    return tuple(
        ExperimentCell(
            regime=regime,
            observed_visits=observed_visits,
            treatment_pattern=treatment_pattern,
            adherence_known=adherence_known,
        )
        for regime in ("A", "B", "C", "D")
        for observed_visits in (1, 2, 3, 4)
        for treatment_pattern in ("stable", "switch")
        for adherence_known in (True, False)
    )


def _huber(value: float, delta: float) -> float:
    abs_value = abs(value)
    if abs_value <= delta:
        return 0.5 * value * value
    return delta * (abs_value - 0.5 * delta)


def _estimated_parameter_names(cell: ExperimentCell) -> tuple[str, ...]:
    if cell.regime in {"A", "B"}:
        return ()
    if cell.regime == "D" and cell.treatment_pattern == "switch":
        return (
            "mu0_mm_per_month",
            "q_eff_per_month",
            "response_gain_mm_per_month",
        )
    return (
        "mu0_mm_per_month",
        "q_eff_per_month",
    )


def _control_for_regime(visit: SyntheticVisit, cell: ExperimentCell) -> ControlVector:
    if cell.regime != "D":
        return ControlVector()
    if visit.adherence_effective <= 0.0 or visit.treatment_class == "observation":
        return ControlVector()
    adherence = visit.adherence_effective if cell.adherence_known else 1.0
    return treatment_to_control_vector(visit.treatment_class, adherence)


def _keratometry_for_regime(visit: SyntheticVisit, cell: ExperimentCell, population: PopulationParams) -> float:
    if cell.regime == "B":
        return visit.observed_keratometry_D
    return population.reference.keratometry_reference_D


def _simulate_patient_states(
    patient: SyntheticPatient,
    cell: ExperimentCell,
    child: ChildParams,
    population: PopulationParams,
) -> dict[EyeLabel, tuple[MinimalState, ...]]:
    predicted: dict[EyeLabel, tuple[MinimalState, ...]] = {}
    for eye_series in patient.eyes:
        baseline = eye_series.visits[0]
        baseline_axial = baseline.observed_axial_length_mm if cell.regime in {"C", "D"} else None
        baseline_control = _control_for_regime(baseline, cell)
        baseline_keratometry = _keratometry_for_regime(baseline, cell, population)
        state = initialize_state(
            age_years=baseline.age_years,
            spherical_equivalent_D=baseline.observed_spherical_equivalent_D,
            baseline_axial_length_mm=baseline_axial,
            keratometry_D=baseline_keratometry,
            child=child,
            population=population,
            control=baseline_control,
        )
        states = [state]
        for visit_index in range(len(eye_series.visits) - 1):
            visit = eye_series.visits[visit_index]
            control = _control_for_regime(visit, cell)
            keratometry_D = _keratometry_for_regime(visit, cell, population)
            next_state = state
            for age_years in horizon_month_start_ages(visit.age_years, patient.visit_interval_months):
                next_state = canonical_step(
                    state=next_state,
                    control=control,
                    age_years=age_years,
                    keratometry_D=keratometry_D,
                    child=child,
                    population=population,
                )
            state = next_state
            states.append(state)
        predicted[eye_series.eye] = tuple(states)
    return predicted


def _fit_loss(
    patient: SyntheticPatient,
    cell: ExperimentCell,
    predicted_states: dict[EyeLabel, tuple[MinimalState, ...]],
    population: PopulationParams,
) -> float:
    loss = 0.0
    for eye_series in patient.eyes:
        states = predicted_states[eye_series.eye]
        for visit_index in range(1, cell.observed_visits):
            visit = eye_series.visits[visit_index]
            predicted_state = states[visit_index]
            if cell.regime in {"C", "D"}:
                loss += _huber(
                    predicted_state.axial_length_mm - visit.observed_axial_length_mm,
                    delta=0.05,
                )
            predicted_se = observe_spherical_equivalent(predicted_state, population)
            loss += _huber(
                predicted_se - visit.observed_spherical_equivalent_D,
                delta=0.50,
            )
    return loss


def _warm_start_q_eff(
    patient: SyntheticPatient,
    cell: ExperimentCell,
    population: PopulationParams,
    box: ChildParameterBox,
) -> float | None:
    if cell.regime not in {"C", "D"} or cell.observed_visits < 3:
        return None
    visits = patient.eye_series("OD").visits
    try:
        errors = []
        for visit_index in range(3):
            visit = visits[visit_index]
            l_em = emmetropic_axial_length(visit.age_years, population.reference)
            errors.append(visit.observed_axial_length_mm - l_em)
        q_eff = infer_q_eff_from_three_errors(
            e0=errors[0],
            e1=errors[1],
            e2=errors[2],
            dt_months=patient.visit_interval_months,
        )
    except ValueError:
        return None
    if box.q_eff_min_per_month <= q_eff <= box.q_eff_max_per_month:
        return q_eff
    return None


def _axis(lower: float, upper: float, count: int, warm_start: float | None = None) -> tuple[float, ...]:
    if count < 2 or lower == upper:
        return ((warm_start if warm_start is not None else lower),)
    values = [lower + (upper - lower) * idx / (count - 1) for idx in range(count)]
    if warm_start is not None:
        span = (upper - lower) / max(count - 1, 1)
        values.extend(
            [
                max(lower, min(upper, warm_start - span)),
                max(lower, min(upper, warm_start)),
                max(lower, min(upper, warm_start + span)),
            ]
        )
    deduped = sorted({round(value, 12) for value in values})
    return tuple(float(value) for value in deduped)


def _candidate_children(
    nominal_child: ChildParams,
    box: ChildParameterBox,
    estimated_parameters: tuple[str, ...],
    q_eff_warm_start: float | None,
    grid_points: int,
) -> tuple[ChildParams, ...]:
    mu_values = (
        _axis(box.mu0_min_mm_per_month, box.mu0_max_mm_per_month, grid_points)
        if "mu0_mm_per_month" in estimated_parameters
        else (nominal_child.mu0_mm_per_month,)
    )
    q_values = (
        _axis(
            box.q_eff_min_per_month,
            box.q_eff_max_per_month,
            grid_points,
            warm_start=q_eff_warm_start,
        )
        if "q_eff_per_month" in estimated_parameters
        else (nominal_child.q_eff_per_month,)
    )
    xi_values = (
        _axis(
            box.response_gain_min_mm_per_month,
            box.response_gain_max_mm_per_month,
            grid_points,
        )
        if "response_gain_mm_per_month" in estimated_parameters
        else (nominal_child.response_gain_mm_per_month,)
    )
    children: list[ChildParams] = [nominal_child]
    for mu_value in mu_values:
        for q_value in q_values:
            for xi_value in xi_values:
                candidate = ChildParams(
                    mu0_mm_per_month=mu_value,
                    q_eff_per_month=q_value,
                    response_gain_mm_per_month=xi_value,
                    age0_years=nominal_child.age0_years,
                )
                children.append(candidate)
    unique = {
        (
            child.mu0_mm_per_month,
            child.q_eff_per_month,
            child.response_gain_mm_per_month,
        ): child
        for child in children
    }
    return tuple(unique.values())


def _low_confidence_flags(patient: SyntheticPatient, cell: ExperimentCell) -> tuple[str, ...]:
    flags: list[str] = []
    observed_schedule = [visit.treatment_class for visit in patient.eye_series("OD").visits[: cell.observed_visits]]
    if cell.regime in {"A", "B"}:
        flags.append("degraded_structural_mode")
    if cell.regime in {"A", "B"} and "orthokeratology" in observed_schedule:
        flags.append("orthokeratology_without_axial_length")
    if cell.observed_visits < 3:
        flags.append("fewer_than_3_visits_for_q_eff")
    if cell.regime != "D" and any(item != "observation" for item in observed_schedule):
        flags.append("treatment_history_unavailable")
    if cell.regime == "D" and cell.treatment_pattern != "switch":
        flags.append("xi_not_identifiable_without_switch")
    if cell.regime == "D" and cell.treatment_pattern == "switch" and cell.observed_visits < 4:
        flags.append("limited_visits_for_xi")
    if cell.regime == "D" and not cell.adherence_known:
        flags.append("adherence_unknown")
    return tuple(sorted(set(flags)))


def _fit_patient(
    patient: SyntheticPatient,
    cell: ExperimentCell,
    population: PopulationParams,
    box: ChildParameterBox,
    grid_points: int,
) -> _FitResult:
    estimated_parameters = _estimated_parameter_names(cell)
    nominal_child = nominal_child_params_v1(age0_years=patient.baseline_age_years)
    flags = _low_confidence_flags(patient, cell)
    if cell.regime in {"A", "B"} or cell.observed_visits == 1:
        predicted_states = _simulate_patient_states(patient, cell, nominal_child, population)
        return _FitResult(
            estimated_child=nominal_child,
            estimated_parameters=estimated_parameters,
            predicted_states=predicted_states,
            fit_loss=_fit_loss(patient, cell, predicted_states, population),
            low_confidence_flags=flags,
        )

    q_warm_start = _warm_start_q_eff(patient, cell, population, box)
    candidates = _candidate_children(
        nominal_child=nominal_child,
        box=box,
        estimated_parameters=estimated_parameters,
        q_eff_warm_start=q_warm_start,
        grid_points=grid_points,
    )
    best_loss = inf
    best_child = nominal_child
    best_prediction = _simulate_patient_states(patient, cell, nominal_child, population)
    for child in candidates:
        predicted_states = _simulate_patient_states(patient, cell, child, population)
        loss = _fit_loss(patient, cell, predicted_states, population)
        if loss < best_loss:
            best_loss = loss
            best_child = child
            best_prediction = predicted_states
    return _FitResult(
        estimated_child=best_child,
        estimated_parameters=estimated_parameters,
        predicted_states=best_prediction,
        fit_loss=best_loss,
        low_confidence_flags=flags,
    )


def _normalized_parameter_recovery_error(
    true_child: ChildParams,
    estimated_child: ChildParams,
    box: ChildParameterBox,
) -> float:
    spans = {
        "mu0": max(box.mu0_max_mm_per_month - box.mu0_min_mm_per_month, 1e-12),
        "q_eff": max(box.q_eff_max_per_month - box.q_eff_min_per_month, 1e-12),
        "xi": max(
            box.response_gain_max_mm_per_month - box.response_gain_min_mm_per_month,
            1e-12,
        ),
    }
    return fmean(
        [
            abs(estimated_child.mu0_mm_per_month - true_child.mu0_mm_per_month) / spans["mu0"],
            abs(estimated_child.q_eff_per_month - true_child.q_eff_per_month) / spans["q_eff"],
            abs(estimated_child.response_gain_mm_per_month - true_child.response_gain_mm_per_month)
            / spans["xi"],
        ]
    )


def _forecast_mae(
    patient: SyntheticPatient,
    cell: ExperimentCell,
    predicted_states: dict[EyeLabel, tuple[MinimalState, ...]],
    population: PopulationParams,
) -> tuple[float, float]:
    al_errors: list[float] = []
    se_errors: list[float] = []
    for eye_series in patient.eyes:
        states = predicted_states[eye_series.eye]
        for visit_index in range(cell.observed_visits, len(eye_series.visits)):
            truth_state = eye_series.visits[visit_index].state
            predicted_state = states[visit_index]
            al_errors.append(abs(predicted_state.axial_length_mm - truth_state.axial_length_mm))
            se_errors.append(
                abs(
                    observe_spherical_equivalent(predicted_state, population)
                    - observe_spherical_equivalent(truth_state, population)
                )
            )
    return fmean(al_errors), fmean(se_errors)


def _patient_counterfactual_metrics(
    patient: SyntheticPatient,
    cell: ExperimentCell,
    fit: _FitResult,
    population: PopulationParams,
    horizon_months: int,
) -> tuple[float, dict[str, float], dict[str, float]]:
    true_finals: dict[str, list[float]] = {}
    estimated_finals: dict[str, list[float]] = {}
    eye_agreements: list[float] = []
    decision_visit_index = cell.observed_visits - 1
    for eye_series in patient.eyes:
        visit = eye_series.visits[decision_visit_index]
        estimated_state = fit.predicted_states[eye_series.eye][decision_visit_index]
        truth_results = run_counterfactual_scenarios(
            initial_state=visit.state,
            baseline_age_years=visit.age_years,
            child=patient.child_params,
            population=population,
            horizon_months=horizon_months,
            keratometry_D=visit.keratometry_D,
            strategies=DEFAULT_COUNTERFACTUAL_STRATEGIES,
        )
        estimated_results = run_counterfactual_scenarios(
            initial_state=estimated_state,
            baseline_age_years=visit.age_years,
            child=fit.estimated_child,
            population=population,
            horizon_months=horizon_months,
            keratometry_D=visit.keratometry_D,
            strategies=DEFAULT_COUNTERFACTUAL_STRATEGIES,
        )
        eye_agreements.append(pairwise_ranking_agreement(truth_results, estimated_results))
        for strategy_name, trajectory in truth_results.items():
            true_finals.setdefault(strategy_name, []).append(trajectory.final_axial_length_mm)
        for strategy_name, trajectory in estimated_results.items():
            estimated_finals.setdefault(strategy_name, []).append(trajectory.final_axial_length_mm)
    return (
        fmean(eye_agreements),
        {name: fmean(values) for name, values in true_finals.items()},
        {name: fmean(values) for name, values in estimated_finals.items()},
    )


def run_identifiability_experiment_details(
    cell: ExperimentCell,
    cohort_size: int = 8,
    seed: int = 0,
    forecast_visits: int = 2,
    visit_interval_months: int = 1,
    beta_c_library_key: str = "class_agnostic_default",
    measurement_noise_al_mm: float = 0.0,
    measurement_noise_se_D: float = 0.0,
    measurement_noise_keratometry_D: float = 0.0,
    grid_points: int = 5,
    horizon_months: int = 12,
) -> tuple[ExperimentSummary, tuple[PatientExperimentResult, ...]]:
    total_visits = cell.observed_visits + forecast_visits
    switch_visit_index = max(1, cell.observed_visits // 2) if cell.treatment_pattern == "switch" else None
    cohort = generate_synthetic_cohort(
        cohort_size=cohort_size,
        seed=seed,
        total_visits=total_visits,
        visit_interval_months=visit_interval_months,
        treatment_pattern=cell.treatment_pattern,
        adherence_known=cell.adherence_known,
        beta_c_library_key=beta_c_library_key,
        switch_visit_index=switch_visit_index,
        measurement_noise_al_mm=measurement_noise_al_mm,
        measurement_noise_se_D=measurement_noise_se_D,
        measurement_noise_keratometry_D=measurement_noise_keratometry_D,
    )
    population = replace(
        cohort.population_layer.nominal_population,
        beta_C_signature=cohort.population_layer.beta_C_sensitivity_library[beta_c_library_key],
    )
    box = cohort.population_layer.child_parameter_box
    details: list[PatientExperimentResult] = []
    for patient in cohort.patients:
        fit = _fit_patient(
            patient=patient,
            cell=cell,
            population=population,
            box=box,
            grid_points=grid_points,
        )
        parameter_error = _normalized_parameter_recovery_error(
            true_child=patient.child_params,
            estimated_child=fit.estimated_child,
            box=box,
        )
        al_mae_mm, se_mae_D = _forecast_mae(
            patient=patient,
            cell=cell,
            predicted_states=fit.predicted_states,
            population=population,
        )
        ranking_stability, true_finals, estimated_finals = _patient_counterfactual_metrics(
            patient=patient,
            cell=cell,
            fit=fit,
            population=population,
            horizon_months=horizon_months,
        )
        details.append(
            PatientExperimentResult(
                patient_id=patient.patient_id,
                regime=cell.regime,
                observed_visits=cell.observed_visits,
                estimated_parameters=fit.estimated_parameters,
                parameter_recovery_error=parameter_error,
                al_forecast_mae_mm=al_mae_mm,
                se_forecast_mae_D=se_mae_D,
                ranking_stability=ranking_stability,
                low_confidence_flags=fit.low_confidence_flags,
                true_counterfactual_final_axial_length_mm=true_finals,
                estimated_counterfactual_final_axial_length_mm=estimated_finals,
            )
        )

    parameter_recovery_error = fmean(item.parameter_recovery_error for item in details)
    al_forecast_mae_mm = fmean(item.al_forecast_mae_mm for item in details)
    se_forecast_mae_D = fmean(item.se_forecast_mae_D for item in details)
    ranking_stability = fmean(item.ranking_stability for item in details)
    flag_counts: dict[str, int] = {}
    low_confidence_count = 0
    for item in details:
        if item.low_confidence_flags:
            low_confidence_count += 1
        for flag in item.low_confidence_flags:
            flag_counts[flag] = flag_counts.get(flag, 0) + 1
    summary = ExperimentSummary(
        regime=cell.regime,
        observed_visits=cell.observed_visits,
        treatment_pattern=cell.treatment_pattern,
        adherence_known=cell.adherence_known,
        cohort_size=cohort_size,
        beta_c_library_key=beta_c_library_key,
        parameter_recovery_error=parameter_recovery_error,
        al_forecast_mae_mm=al_forecast_mae_mm,
        se_forecast_mae_D=se_forecast_mae_D,
        ranking_stability=ranking_stability,
        low_confidence_rate=low_confidence_count / len(details),
        low_confidence_flags=flag_counts,
        estimated_parameters=_estimated_parameter_names(cell),
        frozen_parameters=FROZEN_PARAMETERS,
    )
    return summary, tuple(details)


def run_identifiability_experiment(
    cell: ExperimentCell,
    cohort_size: int = 8,
    seed: int = 0,
    forecast_visits: int = 2,
    visit_interval_months: int = 1,
    beta_c_library_key: str = "class_agnostic_default",
    measurement_noise_al_mm: float = 0.0,
    measurement_noise_se_D: float = 0.0,
    measurement_noise_keratometry_D: float = 0.0,
    grid_points: int = 5,
    horizon_months: int = 12,
) -> ExperimentSummary:
    summary, _ = run_identifiability_experiment_details(
        cell=cell,
        cohort_size=cohort_size,
        seed=seed,
        forecast_visits=forecast_visits,
        visit_interval_months=visit_interval_months,
        beta_c_library_key=beta_c_library_key,
        measurement_noise_al_mm=measurement_noise_al_mm,
        measurement_noise_se_D=measurement_noise_se_D,
        measurement_noise_keratometry_D=measurement_noise_keratometry_D,
        grid_points=grid_points,
        horizon_months=horizon_months,
    )
    return summary


def run_paper2_matrix(
    cohort_size: int = 8,
    seed: int = 0,
    forecast_visits: int = 2,
    visit_interval_months: int = 1,
    beta_c_library_key: str = "class_agnostic_default",
    measurement_noise_al_mm: float = 0.0,
    measurement_noise_se_D: float = 0.0,
    measurement_noise_keratometry_D: float = 0.0,
    grid_points: int = 5,
    horizon_months: int = 12,
) -> tuple[ExperimentSummary, ...]:
    summaries: list[ExperimentSummary] = []
    for index, cell in enumerate(build_paper2_matrix()):
        summaries.append(
            run_identifiability_experiment(
                cell=cell,
                cohort_size=cohort_size,
                seed=seed + index,
                forecast_visits=forecast_visits,
                visit_interval_months=visit_interval_months,
                beta_c_library_key=beta_c_library_key,
                measurement_noise_al_mm=measurement_noise_al_mm,
                measurement_noise_se_D=measurement_noise_se_D,
                measurement_noise_keratometry_D=measurement_noise_keratometry_D,
                grid_points=grid_points,
                horizon_months=horizon_months,
            )
        )
    return tuple(summaries)
