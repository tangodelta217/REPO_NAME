from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

MONTHS_PER_YEAR = 12.0
CANONICAL_TIME_STEP_MONTHS = 1.0
CANONICAL_TIME_STEP_YEARS = CANONICAL_TIME_STEP_MONTHS / MONTHS_PER_YEAR

StatementClass = Literal[
    "evidence_established",
    "working_hypothesis",
    "design_decision",
    "speculation",
]
SymbolKind = Literal[
    "time_base",
    "state",
    "control",
    "exogenous",
    "reference",
    "parameter",
    "observation",
]


@dataclass(frozen=True)
class SymbolSpec:
    symbol: str
    canonical_name: str
    runtime_names: tuple[str, ...]
    units: str
    kind: SymbolKind
    statement_class: StatementClass
    definition: str
    notes: str = ""


def months_to_years(months: float) -> float:
    return months / MONTHS_PER_YEAR


def age_years_for_month_offset(baseline_age_years: float, month_offset: int) -> float:
    if month_offset < 0:
        raise ValueError("month_offset must be non-negative")
    return baseline_age_years + months_to_years(float(month_offset))


def assimilated_interval_months(start_age_years: float, end_age_years: float) -> int:
    delta_years = end_age_years - start_age_years
    if delta_years < 0.0:
        raise ValueError("end_age_years must be greater than or equal to start_age_years")
    return round(delta_years * MONTHS_PER_YEAR)


def horizon_month_start_ages(baseline_age_years: float, horizon_months: int) -> tuple[float, ...]:
    if horizon_months < 0:
        raise ValueError("horizon_months must be non-negative")
    return tuple(
        age_years_for_month_offset(baseline_age_years, month_offset)
        for month_offset in range(horizon_months)
    )


def interval_month_start_ages(start_age_years: float, end_age_years: float) -> tuple[float, ...]:
    return horizon_month_start_ages(
        baseline_age_years=start_age_years,
        horizon_months=assimilated_interval_months(start_age_years, end_age_years),
    )


def resolve_keratometry_D(
    observed_keratometry_D: float | None,
    reference_keratometry_D: float,
) -> float:
    if observed_keratometry_D is None:
        return reference_keratometry_D
    return observed_keratometry_D


CANONICAL_SYMBOL_LEDGER: tuple[SymbolSpec, ...] = (
    SymbolSpec(
        symbol="Delta",
        canonical_name="internal_time_step",
        runtime_names=("dt_months",),
        units="month",
        kind="time_base",
        statement_class="design_decision",
        definition="Canonical internal rollout step of the v1/v2 runtime.",
        notes="Frozen at 1 month for the scientific core.",
    ),
    SymbolSpec(
        symbol="a_t",
        canonical_name="age_at_step_start",
        runtime_names=("age_years",),
        units="year",
        kind="exogenous",
        statement_class="design_decision",
        definition="Chronological age at the start of internal monthly step t.",
        notes="Between visits it is interpolated on the monthly grid by a_t = a_0 + t/12.",
    ),
    SymbolSpec(
        symbol="K_t",
        canonical_name="keratometry_at_step_start",
        runtime_names=("keratometry_D",),
        units="D",
        kind="exogenous",
        statement_class="design_decision",
        definition="Exogenous keratometry input used by the refractive reference n_ref(a_t, K_t).",
        notes="Observed when available; otherwise closed to the frozen reference K_ref.",
    ),
    SymbolSpec(
        symbol="x_t",
        canonical_name="eye_state",
        runtime_names=("MinimalState",),
        units="mixed",
        kind="state",
        statement_class="design_decision",
        definition="Canonical three-state eye-level latent state [L_t, C_t, N_t]^T.",
    ),
    SymbolSpec(
        symbol="L_t",
        canonical_name="axial_length",
        runtime_names=("axial_length_mm",),
        units="mm",
        kind="state",
        statement_class="evidence_established",
        definition="Primary structural state: axial length.",
    ),
    SymbolSpec(
        symbol="C_t",
        canonical_name="inhibition_signal",
        runtime_names=("inhibition_mm_per_month",),
        units="mm/month",
        kind="state",
        statement_class="working_hypothesis",
        definition="Effective fast inhibitory signal acting on structural growth.",
    ),
    SymbolSpec(
        symbol="N_t",
        canonical_name="non_axial_refractive_component",
        runtime_names=("refractive_offset_D",),
        units="D",
        kind="state",
        statement_class="working_hypothesis",
        definition="Non-axial refractive component needed to map the latent state to SE.",
    ),
    SymbolSpec(
        symbol="u_t",
        canonical_name="effective_control_exposure",
        runtime_names=("ControlVector",),
        units="dimensionless",
        kind="control",
        statement_class="design_decision",
        definition="Monthly effective treatment exposure vector already weighted by adherence.",
    ),
    SymbolSpec(
        symbol="g_em(a_t)",
        canonical_name="emmetropic_growth",
        runtime_names=("emmetropic_growth_mm_per_month",),
        units="mm/month",
        kind="reference",
        statement_class="design_decision",
        definition="Frozen operating-point emmetropic structural growth curve.",
    ),
    SymbolSpec(
        symbol="L_em(a_t)",
        canonical_name="emmetropic_axial_reference",
        runtime_names=("emmetropic_axial_length",),
        units="mm",
        kind="reference",
        statement_class="design_decision",
        definition="Frozen emmetropic axial reference manifold.",
    ),
    SymbolSpec(
        symbol="n_ref(a_t, K_t)",
        canonical_name="non_axial_reference",
        runtime_names=("non_axial_reference_D",),
        units="D",
        kind="reference",
        statement_class="design_decision",
        definition="Frozen refractive reference for the non-axial state component.",
        notes="K_t enters only through this refractive reference in the canonical v1/v2 core.",
    ),
    SymbolSpec(
        symbol="mu_t",
        canonical_name="slow_excess_drive",
        runtime_names=("excess_drive_mm_per_month",),
        units="mm/month",
        kind="parameter",
        statement_class="design_decision",
        definition="Slow parametric excess-growth drive evaluated at age a_t.",
        notes="Frozen operational law: mu_t = mu_0 * exp(-lambda_mu * (a_t - a_0)).",
    ),
    SymbolSpec(
        symbol="mu_0",
        canonical_name="baseline_slow_excess_drive",
        runtime_names=("mu0_mm_per_month",),
        units="mm/month",
        kind="parameter",
        statement_class="working_hypothesis",
        definition="Baseline child-level excess structural drive at age a_0.",
    ),
    SymbolSpec(
        symbol="q_eff",
        canonical_name="effective_feedback_gain",
        runtime_names=("q_eff_per_month",),
        units="1/month",
        kind="parameter",
        statement_class="working_hypothesis",
        definition="Effective feedback gain acting on the structural deviation from L_em(a_t).",
    ),
    SymbolSpec(
        symbol="xi",
        canonical_name="structural_response_gain",
        runtime_names=("xi", "response_gain_mm_per_month"),
        units="mm/month",
        kind="parameter",
        statement_class="working_hypothesis",
        definition="Child-level absolute structural treatment-response magnitude.",
        notes="beta_C is dimensionless, so xi * beta_C^T * u_t remains in mm/month.",
    ),
    SymbolSpec(
        symbol="beta_C",
        canonical_name="structural_treatment_signature",
        runtime_names=("beta_C", "beta_C_signature"),
        units="dimensionless",
        kind="parameter",
        statement_class="design_decision",
        definition="Frozen relative structural treatment signature.",
        notes="Relative only; not an absolute clinical efficacy claim.",
    ),
    SymbolSpec(
        symbol="beta_N",
        canonical_name="direct_optical_signature",
        runtime_names=("beta_N", "beta_N_signature"),
        units="dimensionless",
        kind="parameter",
        statement_class="design_decision",
        definition="Frozen direct optical/corneal signature in the refractive channel.",
        notes="Orthokeratology is non-zero by design in v1.",
    ),
    SymbolSpec(
        symbol="kappa_N",
        canonical_name="optical_nuisance_scale",
        runtime_names=("kappa_N", "optical_nuisance_scale_D"),
        units="D",
        kind="parameter",
        statement_class="design_decision",
        definition="Population-level refractive scale applied to beta_N.",
    ),
    SymbolSpec(
        symbol="gamma_L",
        canonical_name="axial_to_refractive_slope",
        runtime_names=("gamma_L_D_per_mm",),
        units="D/mm",
        kind="parameter",
        statement_class="design_decision",
        definition="Local operating-point slope linking axial length to SE.",
    ),
    SymbolSpec(
        symbol="lambda_mu",
        canonical_name="slow_drive_decay_rate",
        runtime_names=("lambda_mu_per_year",),
        units="1/year",
        kind="parameter",
        statement_class="design_decision",
        definition="Population-level exponential decay rate of mu_t with age measured in years.",
    ),
)

SYMBOLS_BY_CANONICAL_NAME = {
    item.canonical_name: item
    for item in CANONICAL_SYMBOL_LEDGER
}
SYMBOLS_BY_RUNTIME_NAME = {
    runtime_name: item
    for item in CANONICAL_SYMBOL_LEDGER
    for runtime_name in item.runtime_names
}


def symbol_by_canonical_name(name: str) -> SymbolSpec:
    return SYMBOLS_BY_CANONICAL_NAME[name]


def symbol_by_runtime_name(name: str) -> SymbolSpec:
    return SYMBOLS_BY_RUNTIME_NAME[name]
