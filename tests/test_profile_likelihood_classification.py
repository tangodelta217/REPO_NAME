from __future__ import annotations

from myopia_twin.analysis.profile_likelihood import (
    ProfileSearchSettings,
    classify_profile_shape,
    profile_supported_parameters,
)
from myopia_twin.inference.constrained_fit import ConstrainedFitVisit
from myopia_twin.model.minimal import (
    ChildParams,
    ControlVector,
    canonical_step,
    initialize_state,
    observe_spherical_equivalent,
)
from myopia_twin.population.frozen import nominal_population_params_v1


def _simulate_visits(
    child: ChildParams,
    controls: tuple[ControlVector, ...],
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
        control=controls[0],
    )
    visits = [
        ConstrainedFitVisit(
            age_years=8.0,
            axial_length_mm=state.axial_length_mm,
            spherical_equivalent_D=observe_spherical_equivalent(state, population),
            keratometry_D=43.0,
            treatment_class="observation",
            adherence_effective=1.0,
        )
    ]
    age_years = 8.0
    for control in controls[:-1]:
        current_age_years = age_years
        for _ in range(interval_months):
            state = canonical_step(
                state=state,
                control=control,
                age_years=current_age_years,
                keratometry_D=43.0,
                child=child,
                population=population,
            )
            current_age_years += 1.0 / 12.0
        age_years = current_age_years
        visits.append(
            ConstrainedFitVisit(
                age_years=age_years,
                axial_length_mm=state.axial_length_mm,
                spherical_equivalent_D=observe_spherical_equivalent(state, population),
                keratometry_D=43.0,
                treatment_class="observation",
                adherence_effective=1.0,
            )
        )
    return tuple(visits)


def test_classify_profile_shape_covers_all_verdicts() -> None:
    assert classify_profile_shape(0.20, 0.30, flat_gap_ratio=0.05) == "bounded"
    assert classify_profile_shape(0.01, 0.30, flat_gap_ratio=0.05) == "one_sided_flat"
    assert classify_profile_shape(0.01, 0.02, flat_gap_ratio=0.05) == "broadly_flat"


def test_profile_supported_parameters_runs_on_supported_regime_c_series() -> None:
    child = ChildParams(
        mu0_mm_per_month=0.025,
        q_eff_per_month=0.20,
        response_gain_mm_per_month=0.0,
        age0_years=8.0,
    )
    visits = _simulate_visits(
        child,
        controls=(ControlVector(), ControlVector(), ControlVector(), ControlVector()),
    )
    profiles = profile_supported_parameters(
        regime="C",
        visits=visits,
        settings=ProfileSearchSettings(coarse_grid_points=5, refine_grid_points=5),
    )

    assert {profile.parameter_name for profile in profiles} == {
        "mu0_mm_per_month",
        "q_eff_per_month",
    }
    assert {profile.classification for profile in profiles} <= {
        "bounded",
        "one_sided_flat",
        "broadly_flat",
    }
