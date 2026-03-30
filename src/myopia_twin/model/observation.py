from __future__ import annotations

from myopia_twin._legacy import warn_direct_legacy_import
from myopia_twin.model.state import EyeState, ModelParams

warn_direct_legacy_import(
    direct_path="myopia_twin.model.observation",
    compat_path="myopia_twin.compat.legacy.model",
    v1_path="myopia_twin.model",
)



def observe_axial_length(state: EyeState) -> float:
    """Return predicted axial length in millimeters."""

    return state.axial_length_mm



def observe_cycloplegic_se(state: EyeState, params: ModelParams) -> float:
    """Map latent state to cycloplegic spherical equivalent.

    This is a pragmatic linearized observation model centered on axial length,
    with refractive offset and fast compensation contributions.
    """

    axial_term = params.mm_to_diopter_gain * (
        state.axial_length_mm - params.axial_length_reference_mm
    )
    age_anchor = params.emmetropic_anchor_D - 0.10 * max(state.age_years - 6.0, 0.0)
    return age_anchor - axial_term + state.refractive_offset_D + (
        params.compensation_to_diopter_gain * state.compensation_signal
    )
