from myopia_twin.inference.fit_individual import initialize_state_from_baseline
from myopia_twin.model.state import ModelParams
from myopia_twin.simulation.simulate import simulate_path
from myopia_twin.treatment.ontology import ControlInput



def test_simulation_path_length_matches_controls_plus_initial():
    initial = initialize_state_from_baseline(
        age_years=8.0,
        axial_length_mm=24.0,
        spherical_equivalent_cycloplegic_D=-1.50,
    )
    controls = [ControlInput(), ControlInput(), ControlInput()]
    path = simulate_path(initial, controls, params=ModelParams())
    assert len(path) == 4



def test_treatment_reduces_growth_against_observation():
    params = ModelParams()
    initial = initialize_state_from_baseline(
        age_years=8.0,
        axial_length_mm=24.0,
        spherical_equivalent_cycloplegic_D=-1.50,
        params=params,
    )
    untreated_controls = [ControlInput(treatment_class="observation") for _ in range(12)]
    treated_controls = [
        ControlInput(treatment_class="atropine", atropine_concentration_percent=0.05, adherence=1.0)
        for _ in range(12)
    ]

    untreated = simulate_path(initial, untreated_controls, params=params, parental_myopia_count=2)
    treated = simulate_path(initial, treated_controls, params=params, parental_myopia_count=2)

    assert treated[-1].axial_length_mm < untreated[-1].axial_length_mm
