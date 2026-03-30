from myopia_twin.experiments.counterfactual import (
    pairwise_ranking_agreement,
    run_counterfactual_scenarios,
)
from myopia_twin.population.frozen import nominal_child_params_v1, nominal_population_params_v1
from myopia_twin.synthetic.cohort import generate_synthetic_cohort


def test_counterfactual_runner_preserves_orthok_optical_channel() -> None:
    cohort = generate_synthetic_cohort(
        cohort_size=1,
        seed=13,
        total_visits=4,
        treatment_pattern="stable",
    )
    visit = cohort.patients[0].eye_series("OD").visits[0]
    population = nominal_population_params_v1()

    outputs = run_counterfactual_scenarios(
        initial_state=visit.state,
        baseline_age_years=visit.age_years,
        child=cohort.patients[0].child_params,
        population=population,
        horizon_months=6,
        keratometry_D=visit.keratometry_D,
    )

    assert set(outputs) == {"no_treatment", "environment", "atropine", "orthokeratology"}
    assert (
        outputs["orthokeratology"].final_spherical_equivalent_D
        < outputs["no_treatment"].final_spherical_equivalent_D
    )


def test_pairwise_ranking_agreement_is_one_for_identical_results() -> None:
    cohort = generate_synthetic_cohort(
        cohort_size=1,
        seed=19,
        total_visits=3,
        treatment_pattern="stable",
    )
    visit = cohort.patients[0].eye_series("OD").visits[0]
    outputs = run_counterfactual_scenarios(
        initial_state=visit.state,
        baseline_age_years=visit.age_years,
        child=nominal_child_params_v1(age0_years=visit.age_years),
        population=nominal_population_params_v1(),
        horizon_months=3,
        keratometry_D=visit.keratometry_D,
    )

    assert pairwise_ranking_agreement(outputs, outputs) == 1.0
