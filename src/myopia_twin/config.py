from dataclasses import dataclass


@dataclass(frozen=True)
class TwinConfig:
    """Global configuration for the deterministic digital twin reference implementation."""

    dt_months: float = 1.0
    max_growth_mm_per_month: float = 0.08
    min_growth_mm_per_month: float = 0.0
