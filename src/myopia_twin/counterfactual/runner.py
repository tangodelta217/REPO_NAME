from __future__ import annotations

from dataclasses import dataclass, replace

from myopia_twin.counterfactual.scenarios import (
    CounterfactualScenario,
    default_counterfactual_scenarios,
)
from myopia_twin.model.minimal import (
    ChildParams,
    MinimalState,
    PopulationParams,
    canonical_step,
    observe_spherical_equivalent,
)
from myopia_twin.model.symbols import horizon_month_start_ages, resolve_keratometry_D


@dataclass(frozen=True)
class CounterfactualTrajectory:
    scenario: CounterfactualScenario
    states: tuple[MinimalState, ...]
    final_axial_length_mm: float
    final_spherical_equivalent_D: float
    structural_only_final_axial_length_mm: float | None = None
    structural_only_final_spherical_equivalent_D: float | None = None
    direct_optical_effect_axial_length_mm: float = 0.0
    direct_optical_effect_spherical_equivalent_D: float = 0.0


@dataclass(frozen=True)
class CounterfactualProjection:
    final_axial_length_mm: float
    final_spherical_equivalent_D: float
    delta_vs_no_treatment_axial_length_mm: float
    delta_vs_no_treatment_spherical_equivalent_D: float


@dataclass(frozen=True)
class CounterfactualScenarioResult:
    scenario: CounterfactualScenario
    trajectory: CounterfactualTrajectory
    predicted_structural_effect: CounterfactualProjection
    predicted_direct_optical_effect: CounterfactualProjection
    combined_output_projection: CounterfactualProjection


def _zero_beta_n(population: PopulationParams) -> PopulationParams:
    return replace(
        population,
        beta_N_signature=tuple(0.0 for _ in population.beta_N_signature),
        optical_nuisance_scale_D=0.0,
    )


def _run_single_trajectory(
    *,
    scenario: CounterfactualScenario,
    initial_state: MinimalState,
    baseline_age_years: float,
    child: ChildParams,
    population: PopulationParams,
    horizon_months: int,
    keratometry_D: float | None,
) -> tuple[MinimalState, ...]:
    if horizon_months < 1:
        raise ValueError("horizon_months must be positive")
    keratometry = resolve_keratometry_D(
        observed_keratometry_D=keratometry_D,
        reference_keratometry_D=population.reference.keratometry_reference_D,
    )
    state = initial_state
    states = [state]
    for age_years in horizon_month_start_ages(baseline_age_years, horizon_months):
        state = canonical_step(
            state=state,
            control=scenario.control,
            age_years=age_years,
            keratometry_D=keratometry,
            child=child,
            population=population,
        )
        states.append(state)
    return tuple(states)


def _trajectory_projection(
    *,
    final_state: MinimalState,
    population: PopulationParams,
    no_treatment_axial_length_mm: float,
    no_treatment_spherical_equivalent_D: float,
) -> CounterfactualProjection:
    final_spherical_equivalent_D = observe_spherical_equivalent(final_state, population)
    return CounterfactualProjection(
        final_axial_length_mm=final_state.axial_length_mm,
        final_spherical_equivalent_D=final_spherical_equivalent_D,
        delta_vs_no_treatment_axial_length_mm=(
            final_state.axial_length_mm - no_treatment_axial_length_mm
        ),
        delta_vs_no_treatment_spherical_equivalent_D=(
            final_spherical_equivalent_D - no_treatment_spherical_equivalent_D
        ),
    )


def run_model_conditioned_counterfactuals(
    *,
    initial_state: MinimalState,
    baseline_age_years: float,
    child: ChildParams,
    population: PopulationParams,
    horizon_months: int = 12,
    keratometry_D: float | None = None,
    scenarios: tuple[CounterfactualScenario, ...] | None = None,
) -> dict[str, CounterfactualScenarioResult]:
    scenario_set = scenarios or default_counterfactual_scenarios()
    if not scenario_set:
        raise ValueError("at least one counterfactual scenario is required")

    full_population = population
    structural_population = _zero_beta_n(population)
    full_trajectories = {
        scenario.name: _run_single_trajectory(
            scenario=scenario,
            initial_state=initial_state,
            baseline_age_years=baseline_age_years,
            child=child,
            population=full_population,
            horizon_months=horizon_months,
            keratometry_D=keratometry_D,
        )
        for scenario in scenario_set
    }
    structural_trajectories = {
        scenario.name: _run_single_trajectory(
            scenario=scenario,
            initial_state=initial_state,
            baseline_age_years=baseline_age_years,
            child=child,
            population=structural_population,
            horizon_months=horizon_months,
            keratometry_D=keratometry_D,
        )
        for scenario in scenario_set
    }

    no_treatment_full = full_trajectories["no_treatment"][-1]
    no_treatment_axial_length_mm = no_treatment_full.axial_length_mm
    no_treatment_spherical_equivalent_D = observe_spherical_equivalent(no_treatment_full, full_population)

    outputs: dict[str, CounterfactualScenarioResult] = {}
    for scenario in scenario_set:
        full_states = full_trajectories[scenario.name]
        structural_states = structural_trajectories[scenario.name]
        full_final = full_states[-1]
        structural_final = structural_states[-1]

        combined_projection = _trajectory_projection(
            final_state=full_final,
            population=full_population,
            no_treatment_axial_length_mm=no_treatment_axial_length_mm,
            no_treatment_spherical_equivalent_D=no_treatment_spherical_equivalent_D,
        )
        structural_projection = _trajectory_projection(
            final_state=structural_final,
            population=full_population,
            no_treatment_axial_length_mm=no_treatment_axial_length_mm,
            no_treatment_spherical_equivalent_D=no_treatment_spherical_equivalent_D,
        )
        direct_optical_projection = CounterfactualProjection(
            final_axial_length_mm=(
                combined_projection.final_axial_length_mm
                - structural_projection.final_axial_length_mm
            ),
            final_spherical_equivalent_D=(
                combined_projection.final_spherical_equivalent_D
                - structural_projection.final_spherical_equivalent_D
            ),
            delta_vs_no_treatment_axial_length_mm=(
                combined_projection.delta_vs_no_treatment_axial_length_mm
                - structural_projection.delta_vs_no_treatment_axial_length_mm
            ),
            delta_vs_no_treatment_spherical_equivalent_D=(
                combined_projection.delta_vs_no_treatment_spherical_equivalent_D
                - structural_projection.delta_vs_no_treatment_spherical_equivalent_D
            ),
        )
        outputs[scenario.name] = CounterfactualScenarioResult(
            scenario=scenario,
            trajectory=CounterfactualTrajectory(
                scenario=scenario,
                states=full_states,
                final_axial_length_mm=combined_projection.final_axial_length_mm,
                final_spherical_equivalent_D=combined_projection.final_spherical_equivalent_D,
                structural_only_final_axial_length_mm=structural_projection.final_axial_length_mm,
                structural_only_final_spherical_equivalent_D=structural_projection.final_spherical_equivalent_D,
                direct_optical_effect_axial_length_mm=direct_optical_projection.final_axial_length_mm,
                direct_optical_effect_spherical_equivalent_D=direct_optical_projection.final_spherical_equivalent_D,
            ),
            predicted_structural_effect=structural_projection,
            predicted_direct_optical_effect=direct_optical_projection,
            combined_output_projection=combined_projection,
        )
    return outputs


def run_counterfactual_scenarios(
    initial_state: MinimalState,
    baseline_age_years: float,
    child: ChildParams,
    population: PopulationParams,
    horizon_months: int = 12,
    keratometry_D: float | None = None,
    strategies: tuple[CounterfactualScenario, ...] | None = None,
) -> dict[str, CounterfactualTrajectory]:
    results = run_model_conditioned_counterfactuals(
        initial_state=initial_state,
        baseline_age_years=baseline_age_years,
        child=child,
        population=population,
        horizon_months=horizon_months,
        keratometry_D=keratometry_D,
        scenarios=strategies,
    )
    return {name: item.trajectory for name, item in results.items()}


def pairwise_ranking_agreement(
    truth: dict[str, CounterfactualTrajectory],
    estimate: dict[str, CounterfactualTrajectory],
    tolerance_mm: float = 1e-9,
) -> float:
    shared = sorted(set(truth) & set(estimate))
    if len(shared) < 2:
        return 1.0
    agreements = 0
    comparisons = 0
    for idx, left in enumerate(shared):
        for right in shared[idx + 1 :]:
            true_delta = truth[left].final_axial_length_mm - truth[right].final_axial_length_mm
            est_delta = estimate[left].final_axial_length_mm - estimate[right].final_axial_length_mm
            true_sign = 0 if abs(true_delta) <= tolerance_mm else (1 if true_delta > 0.0 else -1)
            est_sign = 0 if abs(est_delta) <= tolerance_mm else (1 if est_delta > 0.0 else -1)
            if true_sign == est_sign:
                agreements += 1
            comparisons += 1
    return agreements / comparisons
