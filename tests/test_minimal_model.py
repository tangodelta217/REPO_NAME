from math import isclose

from myopia_twin.inference.reduced_model import (
    infer_net_drive_from_three_errors,
    infer_q_eff_from_three_errors,
    reduced_error_step,
)
from myopia_twin.model.minimal import (
    MinimalState,
    ControlVector,
    canonical_step,
    observe_spherical_equivalent,
)
from myopia_twin.population.frozen import nominal_child_params_v1, nominal_population_params_v1


def test_reduced_model_recovers_q_eff_exactly_from_three_errors() -> None:
    q_eff = 0.18
    net_drive = 0.025
    e0 = 0.40
    e1 = reduced_error_step(e0, q_eff_per_month=q_eff, net_drive_mm_per_month=net_drive)
    e2 = reduced_error_step(e1, q_eff_per_month=q_eff, net_drive_mm_per_month=net_drive)

    recovered_q = infer_q_eff_from_three_errors(e0=e0, e1=e1, e2=e2)
    recovered_net = infer_net_drive_from_three_errors(e0=e0, e1=e1, e2=e2)

    assert isclose(recovered_q, q_eff, rel_tol=1e-12, abs_tol=1e-12)
    assert isclose(recovered_net, net_drive, rel_tol=1e-12, abs_tol=1e-12)


def test_reduced_model_is_open_loop_when_q_eff_is_zero() -> None:
    e0 = 0.30
    net_drive = 0.02
    e1 = reduced_error_step(e0, q_eff_per_month=0.0, net_drive_mm_per_month=net_drive)
    e2 = reduced_error_step(e1, q_eff_per_month=0.0, net_drive_mm_per_month=net_drive)

    assert isclose(e1 - e0, net_drive, rel_tol=1e-12, abs_tol=1e-12)
    assert isclose(e2 - e1, net_drive, rel_tol=1e-12, abs_tol=1e-12)


def test_orthokeratology_has_direct_optical_channel() -> None:
    population = nominal_population_params_v1()
    child = nominal_child_params_v1(age0_years=8.0)
    state = MinimalState(
        axial_length_mm=24.0,
        inhibition_mm_per_month=0.02,
        refractive_offset_D=29.0,
    )
    control_none = ControlVector()
    control_ok = ControlVector(orthokeratology=1.0)

    no_tx_next = canonical_step(
        state=state,
        control=control_none,
        age_years=8.0,
        keratometry_D=43.0,
        child=child,
        population=population,
    )
    ok_next = canonical_step(
        state=state,
        control=control_ok,
        age_years=8.0,
        keratometry_D=43.0,
        child=child,
        population=population,
    )

    se_no_tx = observe_spherical_equivalent(no_tx_next, population)
    se_ok = observe_spherical_equivalent(ok_next, population)

    assert se_ok < se_no_tx
