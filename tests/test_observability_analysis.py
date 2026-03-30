from math import isclose

from myopia_twin.model.analysis import (
    axial_se_is_locally_observable,
    axial_se_observability_minor,
    determinant_3x3,
    discrete_local_stability_sufficient,
    se_only_observability_determinant,
)


def test_axial_plus_se_minor_has_nonzero_determinant() -> None:
    minor = axial_se_observability_minor(dt_months=1.0, gamma_L_D_per_mm=1.25)
    assert isclose(determinant_3x3(minor), 1.0, rel_tol=1e-12, abs_tol=1e-12)
    assert axial_se_is_locally_observable(dt_months=1.0, gamma_L_D_per_mm=1.25)


def test_se_only_observability_degenerates_when_time_scales_collapse() -> None:
    det_value = se_only_observability_determinant(
        dt_months=1.0,
        rho_C=0.92,
        rho_N=0.92,
        q_eff_per_month=0.0,
        gamma_L_D_per_mm=1.25,
    )
    assert isclose(det_value, 0.0, rel_tol=1e-12, abs_tol=1e-12)


def test_discrete_local_stability_helper_matches_spec() -> None:
    assert discrete_local_stability_sufficient(dt_months=1.0, rho_N=0.92, q_eff_per_month=0.20)
    assert not discrete_local_stability_sufficient(dt_months=1.0, rho_N=1.05, q_eff_per_month=0.20)
    assert not discrete_local_stability_sufficient(dt_months=1.0, rho_N=0.92, q_eff_per_month=0.0)
    assert not discrete_local_stability_sufficient(dt_months=1.0, rho_N=0.92, q_eff_per_month=1.20)
