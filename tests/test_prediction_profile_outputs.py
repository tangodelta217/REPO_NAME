from __future__ import annotations

from myopia_twin.analysis.prediction_profiles import profile_al_prediction_horizons
from myopia_twin.analysis.profile_likelihood import ProfileSearchSettings
from myopia_twin.inference.constrained_fit import ConstrainedFitVisit
from myopia_twin.model.minimal import (
    ChildParams,
    ControlVector,
    canonical_step,
    initialize_state,
    observe_spherical_equivalent,
)
from myopia_twin.population.frozen import nominal_population_params_v1


def _simulate_yearly_regime_d_visits() -> tuple[ConstrainedFitVisit, ...]:
    child = ChildParams(
        mu0_mm_per_month=0.020,
        q_eff_per_month=0.18,
        response_gain_mm_per_month=0.008,
        age0_years=8.0,
    )
    controls = (
        ControlVector(),
        ControlVector(),
        ControlVector(atropine=1.0),
        ControlVector(atropine=1.0),
        ControlVector(atropine=1.0),
    )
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
    for index, control in enumerate(controls[:-1]):
        current_age_years = age_years
        for _ in range(12):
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
        next_control = controls[index + 1]
        visits.append(
            ConstrainedFitVisit(
                age_years=age_years,
                axial_length_mm=state.axial_length_mm,
                spherical_equivalent_D=observe_spherical_equivalent(state, population),
                keratometry_D=43.0,
                treatment_class=("atropine" if next_control.atropine > 0.0 else "observation"),
                adherence_effective=1.0,
            )
        )
    return tuple(visits)


def test_prediction_profiles_emit_al_horizons_12_24_36() -> None:
    visits = _simulate_yearly_regime_d_visits()
    profiles = profile_al_prediction_horizons(
        regime="D",
        visits=visits,
        settings=ProfileSearchSettings(coarse_grid_points=5, refine_grid_points=5),
    )

    assert [profile.horizon_months for profile in profiles] == [12, 24, 36]
    assert profiles[0].best_prediction_axial_length_mm < profiles[1].best_prediction_axial_length_mm < profiles[2].best_prediction_axial_length_mm
    assert {profile.classification for profile in profiles} <= {
        "bounded",
        "one_sided_flat",
        "broadly_flat",
    }
