from __future__ import annotations

from dataclasses import dataclass

from myopia_twin._legacy import warn_direct_legacy_import

warn_direct_legacy_import(
    direct_path="myopia_twin.model.state",
    compat_path="myopia_twin.compat.legacy.model",
    v1_path="myopia_twin.model",
)


@dataclass(frozen=True)
class EyeState:
    """Internal latent state of one eye at a given monthly step.

    Attributes
    ----------
    axial_length_mm:
        Structural primary state.
    refractive_offset_D:
        Non-axial refractive component.
    growth_drive_mm_per_month:
        Latent tendency to elongate.
    compensation_signal:
        Fast visual / choroidal compensation proxy. Dimensionless.
    age_years:
        Chronological age at the current step.
    """

    axial_length_mm: float
    refractive_offset_D: float
    growth_drive_mm_per_month: float
    compensation_signal: float
    age_years: float


@dataclass(frozen=True)
class ModelParams:
    """Parsimonious reference parameters for the v0 deterministic model.

    This parameterization is intentionally simple and NOT clinically validated.
    It exists to support simulation, synthetic data generation, and early
    identifiability experiments.
    """

    # Observation model
    emmetropic_anchor_D: float = 1.50
    axial_length_reference_mm: float = 23.0
    mm_to_diopter_gain: float = 2.0
    compensation_to_diopter_gain: float = 0.10

    # Growth / age
    growth_drive_persistence: float = 0.70
    compensation_persistence: float = 0.65
    refractive_offset_persistence: float = 0.98
    base_growth_mm_per_month: float = 0.025
    age_slowdown_per_year: float = 0.0025
    parental_myopia_mm_per_month: float = 0.003

    # Environment
    outdoor_protection_mm_per_month_per_hour: float = 0.002
    nearwork_penalty_mm_per_month_per_hour: float = 0.001

    # Treatment efficacy (reference placeholders)
    atropine_gain_per_percent: float = 0.16
    spectacles_gain_mm_per_month: float = 0.006
    soft_cl_gain_mm_per_month: float = 0.007
    orthok_gain_mm_per_month: float = 0.008
    combination_bonus_mm_per_month: float = 0.003

    # Compensation coupling
    optical_compensation_strength: float = 0.20
    compensation_to_growth_gain: float = 0.004

    # Age drift in optical offset
    refractive_offset_age_drift_D_per_year: float = -0.02
