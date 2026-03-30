from math import isclose

from myopia_twin.model.minimal import (
    emmetropic_axial_length,
    emmetropic_growth_mm_per_month,
    emmetropic_se_reference_D,
    non_axial_reference_D,
    observe_spherical_equivalent,
    MinimalState,
)
from myopia_twin.population.frozen import (
    frozen_population_layer_v1,
    nominal_child_params_v1,
    nominal_population_params_v1,
)


def test_emmetropic_axial_reference_is_monotone_and_slowing() -> None:
    population = nominal_population_params_v1()
    ref = population.reference

    l6 = emmetropic_axial_length(6.0, ref)
    l9 = emmetropic_axial_length(9.0, ref)
    l12 = emmetropic_axial_length(12.0, ref)
    l15 = emmetropic_axial_length(15.0, ref)

    g6 = emmetropic_growth_mm_per_month(6.0, ref)
    g9 = emmetropic_growth_mm_per_month(9.0, ref)
    g12 = emmetropic_growth_mm_per_month(12.0, ref)

    assert l6 < l9 < l12 < l15
    assert g6 > g9 > g12 > 0.0


def test_non_axial_reference_reproduces_emmetropic_se_reference() -> None:
    population = nominal_population_params_v1()
    ref = population.reference
    age = 8.0
    l_em = emmetropic_axial_length(age, ref)
    n_ref = non_axial_reference_D(age, ref.keratometry_reference_D, population)
    state = MinimalState(
        axial_length_mm=l_em,
        inhibition_mm_per_month=0.0,
        refractive_offset_D=n_ref,
    )
    se = observe_spherical_equivalent(state, population)
    assert isclose(se, emmetropic_se_reference_D(age, ref), rel_tol=1e-12, abs_tol=1e-12)


def test_frozen_population_layer_contains_nominal_child() -> None:
    layer = frozen_population_layer_v1()
    child = nominal_child_params_v1(age0_years=8.0)
    assert layer.child_parameter_box.contains(child)
    assert layer.nominal_population.beta_N_signature[3] < 0.0
    assert "class_agnostic_default" in layer.beta_C_sensitivity_library
