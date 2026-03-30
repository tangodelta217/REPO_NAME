from myopia_twin.inference.constrained_fit import ConstrainedFitVisit, fit_constrained_eye
from myopia_twin.model.minimal import ChildParams, ControlVector, canonical_step, initialize_state, observe_spherical_equivalent
from myopia_twin.population.frozen import nominal_population_params_v1


def _synthetic_visits(
    child: ChildParams,
    controls: tuple[ControlVector, ...],
    adherence_known: bool,
) -> tuple[ConstrainedFitVisit, ...]:
    population = nominal_population_params_v1()
    state = initialize_state(
        age_years=8.0,
        spherical_equivalent_D=-0.75,
        baseline_axial_length_mm=23.0,
        keratometry_D=43.0,
        child=child,
        population=population,
        control=controls[0],
    )
    visits = []
    age_years = 8.0
    for index, control in enumerate(controls):
        treatment_class = "orthokeratology" if control.orthokeratology > 0.0 else "observation"
        visits.append(
            ConstrainedFitVisit(
                age_years=age_years,
                axial_length_mm=state.axial_length_mm,
                spherical_equivalent_D=observe_spherical_equivalent(state, population),
                keratometry_D=43.0,
                treatment_class=treatment_class,
                adherence_effective=(1.0 if adherence_known else None),
            )
        )
        if index == len(controls) - 1:
            break
        state = canonical_step(
            state=state,
            control=control,
            age_years=age_years,
            keratometry_D=43.0,
            child=child,
            population=population,
        )
        age_years += 1.0 / 12.0
    return tuple(visits)


def test_two_visits_in_regime_c_flags_q_eff_as_low_confidence() -> None:
    visits = _synthetic_visits(
        child=ChildParams(
            mu0_mm_per_month=0.025,
            q_eff_per_month=0.20,
            response_gain_mm_per_month=0.0,
            age0_years=8.0,
        ),
        controls=(ControlVector(), ControlVector()),
        adherence_known=True,
    )

    result = fit_constrained_eye(regime="C", visits=visits)

    assert "q_eff_not_supported_by_visit_count" in result.identifiability_warnings
    assert "fewer_than_3_visits_for_q_eff" in result.low_confidence_reasons
    assert "q_eff_fixed_to_nominal_prior" in result.low_confidence_reasons


def test_stable_orthokeratology_without_adherence_blocks_xi_estimation() -> None:
    visits = _synthetic_visits(
        child=ChildParams(
            mu0_mm_per_month=0.020,
            q_eff_per_month=0.20,
            response_gain_mm_per_month=0.010,
            age0_years=8.0,
        ),
        controls=(
            ControlVector(orthokeratology=1.0),
            ControlVector(orthokeratology=1.0),
            ControlVector(orthokeratology=1.0),
            ControlVector(orthokeratology=1.0),
        ),
        adherence_known=False,
    )

    result = fit_constrained_eye(regime="D", visits=visits)

    assert not result.fitted_params.response_gain_estimated
    assert "xi_not_supported_without_treatment_variation" in result.identifiability_warnings
    assert "adherence_not_informative" in result.low_confidence_reasons
    assert "orthokeratology_with_fixed_response_gain" in result.low_confidence_reasons
