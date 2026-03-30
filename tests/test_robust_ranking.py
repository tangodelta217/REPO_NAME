from myopia_twin.analysis.robust_ranking import robust_partial_order, run_robust_counterfactual_ranking
from myopia_twin.experiments.counterfactual import CounterfactualScenario, CounterfactualTrajectory
from myopia_twin.inference.abstention import decide_abstention
from myopia_twin.inference.constrained_fit import ConstrainedFitVisit
from myopia_twin.inference.set_valued import fit_admissible_set
from myopia_twin.model.minimal import ControlVector, MinimalState
from myopia_twin.model.minimal import canonical_step, initialize_state, observe_spherical_equivalent
from myopia_twin.population.frozen import nominal_population_params_v1, nominal_child_params_v1


def _trajectory(name: str, final_axial_length_mm: float, final_spherical_equivalent_D: float) -> CounterfactualTrajectory:
    scenario = CounterfactualScenario(
        name=name,
        control=ControlVector(),
        description=f"scenario {name}",
    )
    state = MinimalState(
        axial_length_mm=final_axial_length_mm,
        inhibition_mm_per_month=0.0,
        refractive_offset_D=0.0,
    )
    return CounterfactualTrajectory(
        scenario=scenario,
        states=(state,),
        final_axial_length_mm=final_axial_length_mm,
        final_spherical_equivalent_D=final_spherical_equivalent_D,
    )


def test_robust_partial_order_finds_unique_structural_winner() -> None:
    relations = robust_partial_order(
        {
            "A": (_trajectory("A", 23.40, -1.0), _trajectory("A", 23.45, -1.1)),
            "B": (_trajectory("B", 23.60, -0.8), _trajectory("B", 23.65, -0.9)),
            "C": (_trajectory("C", 23.80, -0.7), _trajectory("C", 23.90, -0.8)),
        }
    )
    decision = decide_abstention(
        maximal_scenarios=("A",),
        pairwise_relations=tuple(item.relation for item in relations),
        admissible_member_count=2,
    )

    assert {item.relation for item in relations} == {"left_dominates"}
    assert decision.status == "evaluable"
    assert decision.maximal_scenarios == ("A",)


def test_robust_partial_order_enters_gray_zone_when_orders_flip() -> None:
    relations = robust_partial_order(
        {
            "A": (_trajectory("A", 23.40, -1.0), _trajectory("A", 23.70, -1.1)),
            "B": (_trajectory("B", 23.60, -0.8), _trajectory("B", 23.50, -0.9)),
        }
    )
    decision = decide_abstention(
        maximal_scenarios=("A", "B"),
        pairwise_relations=tuple(item.relation for item in relations),
        admissible_member_count=2,
    )

    assert relations[0].relation == "incomparable"
    assert decision.status == "gray_zone"
    assert "ranking_partial_order_incomplete" in decision.reasons
    assert "multiple_robustly_maximal_scenarios" in decision.reasons


def test_run_robust_counterfactual_ranking_returns_visible_decision_surface() -> None:
    population = nominal_population_params_v1()
    child = nominal_child_params_v1(age0_years=8.0)
    state = initialize_state(
        age_years=8.0,
        spherical_equivalent_D=-0.75,
        baseline_axial_length_mm=23.0,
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
            treatment_class="observation",
            adherence_effective=1.0,
        )
    ]
    age_years = 8.0
    controls = (
        ControlVector(),
        ControlVector(),
        ControlVector(atropine=1.0),
        ControlVector(atropine=1.0),
    )
    for control in controls:
        for _ in range(6):
            state = canonical_step(
                state=state,
                control=control,
                age_years=age_years,
                keratometry_D=43.0,
                child=child,
                population=population,
            )
            age_years += 1.0 / 12.0
        visits.append(
            ConstrainedFitVisit(
                age_years=age_years,
                axial_length_mm=state.axial_length_mm,
                spherical_equivalent_D=observe_spherical_equivalent(state, population),
                keratometry_D=43.0,
                treatment_class=("atropine" if control.atropine > 0.0 else "observation"),
                adherence_effective=1.0,
            )
        )

    set_fit = fit_admissible_set(
        regime="D",
        visits=tuple(visits),
        objective_gap_ratio=0.15,
        coarse_grid_points=5,
        refine_grid_points=5,
    )
    ranking = run_robust_counterfactual_ranking(set_fit, horizon_months=12)

    assert ranking.decision.status in {"evaluable", "gray_zone"}
    assert {item.scenario_name for item in ranking.scenario_summaries} == {
        "no_treatment",
        "environment",
        "atropine",
        "orthokeratology",
    }
    assert ranking.pairwise_relations
