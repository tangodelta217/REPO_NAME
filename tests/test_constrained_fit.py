from math import isclose

from myopia_twin.inference.constrained_fit import ConstrainedFitVisit, fit_constrained_eye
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
    baseline_age_years: float = 8.0,
    baseline_axial_length_mm: float = 23.05,
    baseline_se_D: float = -0.75,
    interval_months: int = 6,
) -> tuple[ConstrainedFitVisit, ...]:
    population = nominal_population_params_v1()
    state = initialize_state(
        age_years=baseline_age_years,
        spherical_equivalent_D=baseline_se_D,
        baseline_axial_length_mm=baseline_axial_length_mm,
        keratometry_D=43.0,
        child=child,
        population=population,
        control=controls[0],
    )
    visits = [
        ConstrainedFitVisit(
            age_years=baseline_age_years,
            axial_length_mm=state.axial_length_mm,
            spherical_equivalent_D=observe_spherical_equivalent(state, population),
            keratometry_D=43.0,
            treatment_class="observation",
            adherence_effective=1.0,
        )
    ]
    age_years = baseline_age_years
    for index, control in enumerate(controls[:-1]):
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
        next_control = controls[index + 1]
        visits.append(
            ConstrainedFitVisit(
                age_years=age_years,
                axial_length_mm=state.axial_length_mm,
                spherical_equivalent_D=observe_spherical_equivalent(state, population),
                keratometry_D=43.0,
                treatment_class=(
                    "atropine"
                    if next_control.atropine > 0.0
                    else "observation"
                ),
                adherence_effective=(1.0 if next_control.atropine > 0.0 else 1.0),
            )
        )
    return tuple(visits)


def test_regime_c_recovers_q_eff_and_mu0_on_synthetic_observation_series() -> None:
    child = ChildParams(
        mu0_mm_per_month=0.025,
        q_eff_per_month=0.20,
        response_gain_mm_per_month=0.0,
        age0_years=8.0,
    )
    visits = _simulate_visits(
        child=child,
        controls=(
            ControlVector(),
            ControlVector(),
            ControlVector(),
            ControlVector(),
        ),
        interval_months=6,
    )

    result = fit_constrained_eye(regime="C", visits=visits)

    assert result.support_status == "supported"
    assert result.fitted_params.q_eff_estimated
    assert not result.fitted_params.response_gain_estimated
    assert result.feasible_boxes.profile_class == "contracted_point"
    assert result.provenance_warnings == ()
    assert result.forecasts_12_24_36m == result.forecast_12_24_36m
    assert isclose(result.fitted_params.q_eff_per_month, child.q_eff_per_month, abs_tol=0.035)
    assert isclose(result.fitted_params.mu0_mm_per_month, child.mu0_mm_per_month, abs_tol=0.010)
    assert result.fit_quality.observation_mae_al_mm < 0.02
    assert result.fit_quality.observation_mae_se_D < 0.05


def test_regime_d_recovers_response_gain_when_treatment_switch_is_informative() -> None:
    child = ChildParams(
        mu0_mm_per_month=0.020,
        q_eff_per_month=0.20,
        response_gain_mm_per_month=0.010,
        age0_years=8.0,
    )
    visits = _simulate_visits(
        child=child,
        controls=(
            ControlVector(),
            ControlVector(),
            ControlVector(atropine=1.0),
            ControlVector(atropine=1.0),
            ControlVector(atropine=1.0),
        ),
        interval_months=6,
    )

    result = fit_constrained_eye(regime="D", visits=visits)

    assert result.support_status == "supported"
    assert result.fitted_params.response_gain_estimated
    assert "xi_not_supported_without_treatment_variation" not in result.identifiability_warnings
    assert isclose(result.fitted_params.response_gain_mm_per_month, child.response_gain_mm_per_month, abs_tol=0.004)
    assert result.fit_quality.observation_mae_al_mm < 0.03
    assert result.fit_quality.observation_mae_se_D < 0.08


def test_regime_d_downgrades_to_profile_only_when_treatment_history_is_uninformative() -> None:
    child = ChildParams(
        mu0_mm_per_month=0.020,
        q_eff_per_month=0.20,
        response_gain_mm_per_month=0.010,
        age0_years=8.0,
    )
    visits = _simulate_visits(
        child=child,
        controls=(
            ControlVector(),
            ControlVector(),
            ControlVector(),
            ControlVector(),
        ),
        interval_months=6,
    )

    result = fit_constrained_eye(regime="D", visits=visits)

    assert result.support_status == "low_confidence"
    assert result.feasible_boxes.profile_class == "profile_only"
    assert "xi_not_supported_without_treatment_variation" in result.identifiability_warnings
    assert "profile_class_profile_only" in result.low_confidence_reasons
