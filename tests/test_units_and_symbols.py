from math import exp, isclose

from myopia_twin.model.minimal import (
    ControlVector,
    MinimalState,
    canonical_step,
    excess_drive_mm_per_month,
    structural_treatment_signal_mm_per_month,
)
from myopia_twin.model.symbols import (
    CANONICAL_TIME_STEP_MONTHS,
    CANONICAL_TIME_STEP_YEARS,
    MONTHS_PER_YEAR,
    assimilated_interval_months,
    interval_month_start_ages,
    resolve_keratometry_D,
    symbol_by_canonical_name,
)
from myopia_twin.population.frozen import nominal_child_params_v1, nominal_population_params_v1


def test_time_base_and_age_interpolation_are_closed_monthly() -> None:
    assert CANONICAL_TIME_STEP_MONTHS == 1.0
    assert isclose(CANONICAL_TIME_STEP_YEARS, 1.0 / MONTHS_PER_YEAR, rel_tol=0.0, abs_tol=1e-12)
    assert assimilated_interval_months(8.0, 8.5) == 6

    ages = interval_month_start_ages(8.0, 8.5)
    assert len(ages) == 6
    assert isclose(ages[0], 8.0, rel_tol=0.0, abs_tol=1e-12)
    assert isclose(ages[-1], 8.0 + 5.0 / 12.0, rel_tol=0.0, abs_tol=1e-12)


def test_mu_t_rule_is_age_anchored_and_dimensionally_closed() -> None:
    population = nominal_population_params_v1()
    child = nominal_child_params_v1(age0_years=8.0)

    mu_at_baseline = excess_drive_mm_per_month(8.0, child, population)
    mu_one_year_later = excess_drive_mm_per_month(9.0, child, population)

    assert isclose(mu_at_baseline, child.mu0_mm_per_month, rel_tol=0.0, abs_tol=1e-12)
    assert isclose(
        mu_one_year_later,
        child.mu0_mm_per_month * exp(-population.lambda_mu_per_year),
        rel_tol=0.0,
        abs_tol=1e-12,
    )


def test_symbol_ledger_closes_xi_age_and_keratometry_units() -> None:
    xi = symbol_by_canonical_name("structural_response_gain")
    beta_c = symbol_by_canonical_name("structural_treatment_signature")
    a_t = symbol_by_canonical_name("age_at_step_start")
    k_t = symbol_by_canonical_name("keratometry_at_step_start")
    lambda_mu = symbol_by_canonical_name("slow_drive_decay_rate")

    assert xi.units == "mm/month"
    assert "response_gain_mm_per_month" in xi.runtime_names
    assert beta_c.units == "dimensionless"
    assert a_t.units == "year"
    assert k_t.units == "D"
    assert lambda_mu.units == "1/year"


def test_xi_matches_structural_signal_units_in_runtime() -> None:
    population = nominal_population_params_v1()
    child = nominal_child_params_v1(age0_years=8.0)

    signal = structural_treatment_signal_mm_per_month(
        control=ControlVector(atropine=1.0),
        child=child,
        population=population,
    )

    assert isclose(signal, child.response_gain_mm_per_month, rel_tol=0.0, abs_tol=1e-12)


def test_keratometry_is_exogenous_and_refractive_only_in_canonical_step() -> None:
    population = nominal_population_params_v1()
    child = nominal_child_params_v1(age0_years=8.0)
    state = MinimalState(
        axial_length_mm=24.0,
        inhibition_mm_per_month=0.02,
        refractive_offset_D=29.0,
    )

    low_k = canonical_step(
        state=state,
        control=ControlVector(),
        age_years=8.0,
        keratometry_D=42.0,
        child=child,
        population=population,
    )
    high_k = canonical_step(
        state=state,
        control=ControlVector(),
        age_years=8.0,
        keratometry_D=44.0,
        child=child,
        population=population,
    )

    assert isclose(low_k.axial_length_mm, high_k.axial_length_mm, rel_tol=0.0, abs_tol=1e-12)
    assert isclose(low_k.inhibition_mm_per_month, high_k.inhibition_mm_per_month, rel_tol=0.0, abs_tol=1e-12)
    assert not isclose(low_k.refractive_offset_D, high_k.refractive_offset_D, rel_tol=0.0, abs_tol=1e-12)


def test_missing_keratometry_closes_to_reference_keratometry() -> None:
    population = nominal_population_params_v1()
    child = nominal_child_params_v1(age0_years=8.0)
    state = MinimalState(
        axial_length_mm=24.0,
        inhibition_mm_per_month=0.02,
        refractive_offset_D=29.0,
    )
    reference_keratometry = resolve_keratometry_D(
        observed_keratometry_D=None,
        reference_keratometry_D=population.reference.keratometry_reference_D,
    )

    step_with_none = canonical_step(
        state=state,
        control=ControlVector(),
        age_years=8.0,
        keratometry_D=None,
        child=child,
        population=population,
    )
    step_with_reference = canonical_step(
        state=state,
        control=ControlVector(),
        age_years=8.0,
        keratometry_D=reference_keratometry,
        child=child,
        population=population,
    )

    assert step_with_none == step_with_reference
