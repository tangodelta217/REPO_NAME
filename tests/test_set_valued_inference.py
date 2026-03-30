from myopia_twin.inference.constrained_fit import ConstrainedFitVisit
from myopia_twin.inference.feasible_set import fit_feasible_set
from myopia_twin.model.minimal import (
    ChildParams,
    ControlVector,
    canonical_step,
    initialize_state,
    observe_spherical_equivalent,
)
from myopia_twin.model.provenance_observation import ObservationProvenance
from myopia_twin.population.frozen import nominal_population_params_v1


def _simulate_regime_c_visits(
    child: ChildParams,
    *,
    interval_months: int = 6,
) -> tuple[ConstrainedFitVisit, ...]:
    population = nominal_population_params_v1()
    state = initialize_state(
        age_years=8.0,
        spherical_equivalent_D=-0.75,
        baseline_axial_length_mm=23.05,
        keratometry_D=43.0,
        child=child,
        population=population,
        control=ControlVector(),
    )
    visits = [
        ConstrainedFitVisit(
            age_years=8.0,
            axial_length_mm=state.axial_length_mm,
            spherical_equivalent_D=observe_spherical_equivalent(state, population),
            keratometry_D=43.0,
            observation_provenance=ObservationProvenance(),
        )
    ]
    age_years = 8.0
    for visit_index in range(1, 5):
        current_age = age_years
        for _ in range(interval_months):
            state = canonical_step(
                state=state,
                control=ControlVector(),
                age_years=current_age,
                keratometry_D=43.0,
                child=child,
                population=population,
            )
            current_age += 1.0 / 12.0
        age_years = current_age
        provenance = ObservationProvenance()
        if visit_index == 2:
            provenance = ObservationProvenance(
                protocol_id="noncanonical_protocol",
                cycloplegia_status="partial",
            )
        visits.append(
            ConstrainedFitVisit(
                age_years=age_years,
                axial_length_mm=state.axial_length_mm,
                spherical_equivalent_D=observe_spherical_equivalent(state, population),
                keratometry_D=43.0,
                observation_provenance=provenance,
            )
        )
    return tuple(visits)


def test_fit_admissible_set_returns_parameter_intervals_and_provenance_reasons() -> None:
    child = ChildParams(
        mu0_mm_per_month=0.025,
        q_eff_per_month=0.20,
        response_gain_mm_per_month=0.0,
        age0_years=8.0,
    )
    result = fit_feasible_set(
        regime="C",
        visits=_simulate_regime_c_visits(child),
        objective_gap_ratio=0.50,
        coarse_grid_points=5,
        refine_grid_points=5,
    )

    assert len(result.admissible_members) >= 1
    assert result.support_status == "low_confidence"
    assert result.feasible_boxes is not None
    assert result.admissible_theta.mu0_mm_per_month.lower <= child.mu0_mm_per_month <= result.admissible_theta.mu0_mm_per_month.upper
    assert result.admissible_theta.q_eff_per_month is not None
    assert result.admissible_theta.q_eff_per_month.lower <= child.q_eff_per_month <= result.admissible_theta.q_eff_per_month.upper
    assert "noncanonical_cycloplegia" in result.provenance_warnings
    assert "noncanonical_cycloplegia" in result.low_confidence_reasons
    assert "set_valued_q_eff_interval_nontrivial" in result.low_confidence_reasons


def test_fit_feasible_set_blocks_when_axial_length_channel_is_not_observable() -> None:
    child = ChildParams(
        mu0_mm_per_month=0.025,
        q_eff_per_month=0.20,
        response_gain_mm_per_month=0.0,
        age0_years=8.0,
    )
    visits = list(_simulate_regime_c_visits(child))
    blocked_provenance = ObservationProvenance(
        axial_length_observable=False,
    )
    visits[0] = ConstrainedFitVisit(
        age_years=visits[0].age_years,
        axial_length_mm=visits[0].axial_length_mm,
        spherical_equivalent_D=visits[0].spherical_equivalent_D,
        keratometry_D=visits[0].keratometry_D,
        observation_provenance=blocked_provenance,
    )

    result = fit_feasible_set(
        regime="C",
        visits=tuple(visits),
        objective_gap_ratio=0.10,
        coarse_grid_points=5,
        refine_grid_points=5,
    )

    assert result.support_status == "blocked"
    assert result.feasible_boxes is None
    assert result.admissible_members == ()
    assert "axial_length_channel_suppressed" in result.provenance_warnings
