from __future__ import annotations

from dataclasses import dataclass
from math import exp

from myopia_twin.model.symbols import (
    CANONICAL_TIME_STEP_MONTHS,
    resolve_keratometry_D,
)


@dataclass(frozen=True)
class MinimalState:
    """Canonical minimal publicable state for one eye.

    Attributes
    ----------
    axial_length_mm:
        Structural primary state L_t [mm].
    inhibition_mm_per_month:
        Effective fast inhibitory signal C_t [mm / month].
    refractive_offset_D:
        Non-axial refractive component N_t [D].
    """

    axial_length_mm: float
    inhibition_mm_per_month: float
    refractive_offset_D: float


@dataclass(frozen=True)
class ControlVector:
    """Effective monthly control exposure, already weighted by adherence.

    All entries must lie in [0, 1]. The ordering is fixed as:
    atropine, spectacles, soft_contact, orthokeratology, environment.
    """

    atropine: float = 0.0
    spectacles: float = 0.0
    soft_contact: float = 0.0
    orthokeratology: float = 0.0
    environment: float = 0.0

    def as_tuple(self) -> tuple[float, float, float, float, float]:
        return (
            self.atropine,
            self.spectacles,
            self.soft_contact,
            self.orthokeratology,
            self.environment,
        )


@dataclass(frozen=True)
class ReferenceCurves:
    """Smooth reference curves used by the minimal model.

    These coefficients define a *versioned operating point* for synthetic
    studies and constrained inference. They are design-level priors, not a
    claim of universally valid normative pediatric values.
    """

    age_min_years: float
    age_max_years: float
    age_anchor_years: float
    emmetropic_axial_anchor_mm: float
    emmetropic_axial_asymptote_mm: float
    emmetropic_axial_rate_per_year: float
    emmetropic_se_anchor_D: float
    emmetropic_se_age_slope_D_per_year: float
    keratometry_reference_D: float
    se_keratometry_slope_D_per_D: float


@dataclass(frozen=True)
class PopulationParams:
    """Frozen population-level parameters.

    Notes
    -----
    * ``beta_C_signature`` is dimensionless. It encodes relative treatment-class
      signatures only. Absolute structural response magnitude is carried by the
      child-specific parameter ``response_gain_mm_per_month``.
    * ``beta_N_signature`` is dimensionless and only marks direct optical /
      corneal nuisance channels in the refractive observation equation. Its
      absolute scale is carried by ``optical_nuisance_scale_D``.
    """

    gamma_L_D_per_mm: float
    rho_C: float
    rho_N: float
    lambda_mu_per_year: float
    beta_C_signature: tuple[float, float, float, float, float]
    beta_N_signature: tuple[float, float, float, float, float]
    optical_nuisance_scale_D: float
    reference: ReferenceCurves


@dataclass(frozen=True)
class ChildParams:
    """Child-shared inferable parameters for the minimal model.

    Notes
    -----
    ``response_gain_mm_per_month`` is the runtime field name for the canonical
    scientific symbol ``xi`` [mm/month].
    """

    mu0_mm_per_month: float
    q_eff_per_month: float
    response_gain_mm_per_month: float
    age0_years: float


@dataclass(frozen=True)
class ChildParameterBox:
    """Admissible physiological box for child-shared parameters."""

    mu0_min_mm_per_month: float
    mu0_max_mm_per_month: float
    q_eff_min_per_month: float
    q_eff_max_per_month: float
    response_gain_min_mm_per_month: float
    response_gain_max_mm_per_month: float

    def contains(self, child: ChildParams) -> bool:
        return (
            self.mu0_min_mm_per_month <= child.mu0_mm_per_month <= self.mu0_max_mm_per_month
            and self.q_eff_min_per_month <= child.q_eff_per_month <= self.q_eff_max_per_month
            and self.response_gain_min_mm_per_month
            <= child.response_gain_mm_per_month
            <= self.response_gain_max_mm_per_month
        )


# ---------------------------------------------------------------------------
# Reference functions
# ---------------------------------------------------------------------------


def _dot(a: tuple[float, ...], b: tuple[float, ...]) -> float:
    return sum(x * y for x, y in zip(a, b))



def emmetropic_axial_length(age_years: float, ref: ReferenceCurves) -> float:
    """Smooth monotone reference curve L_em(age) [mm]."""

    dt_years = max(age_years - ref.age_anchor_years, 0.0)
    gap = ref.emmetropic_axial_asymptote_mm - ref.emmetropic_axial_anchor_mm
    return ref.emmetropic_axial_asymptote_mm - gap * exp(-ref.emmetropic_axial_rate_per_year * dt_years)



def emmetropic_growth_mm_per_month(age_years: float, ref: ReferenceCurves) -> float:
    """Reference structural growth g_em(age) [mm / month]."""

    dt_years = max(age_years - ref.age_anchor_years, 0.0)
    gap = ref.emmetropic_axial_asymptote_mm - ref.emmetropic_axial_anchor_mm
    return (gap * ref.emmetropic_axial_rate_per_year * exp(-ref.emmetropic_axial_rate_per_year * dt_years)) / 12.0



def emmetropic_se_reference_D(age_years: float, ref: ReferenceCurves) -> float:
    """Reference spherical equivalent along the emmetropic manifold [D]."""

    return ref.emmetropic_se_anchor_D + ref.emmetropic_se_age_slope_D_per_year * (
        age_years - ref.age_anchor_years
    )



def non_axial_reference_D(age_years: float, keratometry_D: float, population: PopulationParams) -> float:
    """Reference non-axial refractive component n_ref(age, K) [D].

    By construction, along the emmetropic manifold the predicted refractive
    output equals the versioned emmetropic SE reference plus a small optional
    keratometric correction.
    """

    l_em = emmetropic_axial_length(age_years, population.reference)
    se_em = emmetropic_se_reference_D(age_years, population.reference)
    keratometry_term = population.reference.se_keratometry_slope_D_per_D * (
        keratometry_D - population.reference.keratometry_reference_D
    )
    return population.gamma_L_D_per_mm * l_em + se_em + keratometry_term



def excess_drive_mm_per_month(
    age_years: float,
    child: ChildParams,
    population: PopulationParams,
) -> float:
    """Slow excessive axial-growth drive mu_t [mm / month]."""

    dt_years = max(age_years - child.age0_years, 0.0)
    return child.mu0_mm_per_month * exp(-population.lambda_mu_per_year * dt_years)


def structural_treatment_signal_mm_per_month(
    control: ControlVector,
    child: ChildParams,
    population: PopulationParams,
) -> float:
    """Return xi * beta_C^T u_t [mm / month]."""

    return child.response_gain_mm_per_month * _dot(
        population.beta_C_signature,
        control.as_tuple(),
    )


def fast_inhibition_target_mm_per_month(
    state: MinimalState,
    control: ControlVector,
    age_years: float,
    child: ChildParams,
    population: PopulationParams,
) -> float:
    """Return the canonical target for C_t [mm / month]."""

    l_em = emmetropic_axial_length(age_years, population.reference)
    return (
        child.q_eff_per_month * (state.axial_length_mm - l_em)
        + structural_treatment_signal_mm_per_month(control, child, population)
    )


def structural_velocity_mm_per_month(
    state: MinimalState,
    age_years: float,
    child: ChildParams,
    population: PopulationParams,
) -> float:
    """Return g_em(a_t) + mu_t - C_t [mm / month]."""

    g_em = emmetropic_growth_mm_per_month(age_years, population.reference)
    mu_t = excess_drive_mm_per_month(age_years, child, population)
    return g_em + mu_t - state.inhibition_mm_per_month


# ---------------------------------------------------------------------------
# Dynamics and observation
# ---------------------------------------------------------------------------


def initialize_state(
    age_years: float,
    spherical_equivalent_D: float,
    baseline_axial_length_mm: float | None,
    keratometry_D: float,
    child: ChildParams,
    population: PopulationParams,
    control: ControlVector | None = None,
) -> MinimalState:
    """Initialize the minimal state at baseline.

    If AL is missing, the state is initialized at the age-specific emmetropic
    reference. This is a degraded mode and must be labelled as such by callers.
    """

    control = control or ControlVector()
    axial = baseline_axial_length_mm
    if axial is None:
        axial = emmetropic_axial_length(age_years, population.reference)
    inhibition = child.q_eff_per_month * (
        axial - emmetropic_axial_length(age_years, population.reference)
    ) + child.response_gain_mm_per_month * _dot(population.beta_C_signature, control.as_tuple())
    refractive_offset = spherical_equivalent_D + population.gamma_L_D_per_mm * axial
    return MinimalState(
        axial_length_mm=axial,
        inhibition_mm_per_month=inhibition,
        refractive_offset_D=refractive_offset,
    )



def canonical_step(
    state: MinimalState,
    control: ControlVector,
    age_years: float,
    keratometry_D: float | None,
    child: ChildParams,
    population: PopulationParams,
    dt_months: float = CANONICAL_TIME_STEP_MONTHS,
) -> MinimalState:
    """Advance the canonical 3-state deterministic system by one time step.

    ``age_years`` is the start-of-step age a_t in years on the internal monthly
    grid. ``keratometry_D`` is the exogenous K_t used only by the refractive
    reference n_ref(a_t, K_t); callers may pass ``None`` to close the channel to
    the frozen reference keratometry.
    """

    if dt_months <= 0.0:
        raise ValueError("dt_months must be positive")
    if child.q_eff_per_month <= 0.0:
        raise ValueError("q_eff_per_month must be strictly positive in the closed-loop model")

    target_inhibition = fast_inhibition_target_mm_per_month(
        state=state,
        control=control,
        age_years=age_years,
        child=child,
        population=population,
    )
    next_inhibition = population.rho_C * state.inhibition_mm_per_month + (1.0 - population.rho_C) * target_inhibition

    resolved_keratometry = resolve_keratometry_D(
        observed_keratometry_D=keratometry_D,
        reference_keratometry_D=population.reference.keratometry_reference_D,
    )
    next_non_axial = (
        population.rho_N * state.refractive_offset_D
        + (1.0 - population.rho_N) * non_axial_reference_D(age_years, resolved_keratometry, population)
        + population.optical_nuisance_scale_D * _dot(population.beta_N_signature, control.as_tuple())
    )

    structural_velocity = structural_velocity_mm_per_month(
        state=state,
        age_years=age_years,
        child=child,
        population=population,
    )
    structural_velocity = max(0.0, structural_velocity)
    next_axial = state.axial_length_mm + dt_months * structural_velocity

    return MinimalState(
        axial_length_mm=next_axial,
        inhibition_mm_per_month=next_inhibition,
        refractive_offset_D=next_non_axial,
    )



def observe_axial_length(state: MinimalState) -> float:
    """Return predicted axial length [mm]."""

    return state.axial_length_mm



def observe_spherical_equivalent(state: MinimalState, population: PopulationParams) -> float:
    """Return predicted cycloplegic spherical equivalent [D]."""

    return -population.gamma_L_D_per_mm * state.axial_length_mm + state.refractive_offset_D


# ---------------------------------------------------------------------------
# Nominal versioned defaults for tests / demos / synthetic experiments
# ---------------------------------------------------------------------------


def synthetic_reference_curves() -> ReferenceCurves:
    """Return versioned nominal reference curves for tests and demos.

    These are operating-point priors for software and synthetic studies. They do
    not claim clinical external validity.
    """

    return ReferenceCurves(
        age_min_years=6.0,
        age_max_years=15.0,
        age_anchor_years=6.0,
        emmetropic_axial_anchor_mm=22.40,
        emmetropic_axial_asymptote_mm=23.60,
        emmetropic_axial_rate_per_year=0.35,
        emmetropic_se_anchor_D=0.50,
        emmetropic_se_age_slope_D_per_year=-0.08,
        keratometry_reference_D=43.0,
        se_keratometry_slope_D_per_D=0.05,
    )



def synthetic_population_params() -> PopulationParams:
    """Return versioned nominal population parameters for tests and demos."""

    return PopulationParams(
        gamma_L_D_per_mm=1.25,
        rho_C=0.45,
        rho_N=0.92,
        lambda_mu_per_year=0.20,
        beta_C_signature=(1.00, 1.00, 1.00, 1.00, 0.25),
        beta_N_signature=(0.00, 0.00, 0.00, -1.00, 0.00),
        optical_nuisance_scale_D=0.20,
        reference=synthetic_reference_curves(),
    )



def synthetic_child_parameter_box() -> ChildParameterBox:
    """Return a physiological box for synthetic identifiability studies."""

    return ChildParameterBox(
        mu0_min_mm_per_month=0.0,
        mu0_max_mm_per_month=0.045,
        q_eff_min_per_month=0.02,
        q_eff_max_per_month=0.60,
        response_gain_min_mm_per_month=0.0,
        response_gain_max_mm_per_month=0.03,
    )
