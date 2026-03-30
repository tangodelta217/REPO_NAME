from __future__ import annotations

from dataclasses import replace

from myopia_twin._legacy import warn_direct_legacy_import
from myopia_twin.model.observation import observe_cycloplegic_se
from myopia_twin.model.state import EyeState, ModelParams

warn_direct_legacy_import(
    direct_path="myopia_twin.inference.fit_individual",
    compat_path="myopia_twin.compat.legacy.inference",
    v1_path="myopia_twin.inference",
)



def initialize_state_from_baseline(
    age_years: float,
    axial_length_mm: float | None,
    spherical_equivalent_cycloplegic_D: float,
    params: ModelParams | None = None,
) -> EyeState:
    """Heuristic initialization from a single baseline visit.

    If axial length is unavailable, the state is initialized at the reference axial
    length and the refractive offset absorbs the baseline refractive condition.
    """

    params = params or ModelParams()
    axial = axial_length_mm if axial_length_mm is not None else params.axial_length_reference_mm
    dummy = EyeState(
        axial_length_mm=axial,
        refractive_offset_D=0.0,
        growth_drive_mm_per_month=params.base_growth_mm_per_month,
        compensation_signal=0.0,
        age_years=age_years,
    )
    predicted = observe_cycloplegic_se(dummy, params)
    offset = spherical_equivalent_cycloplegic_D - predicted
    return replace(dummy, refractive_offset_D=offset)
