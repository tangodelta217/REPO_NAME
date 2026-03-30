from __future__ import annotations

from myopia_twin._legacy import warn_direct_legacy_import
from myopia_twin.model.state import EyeState, ModelParams
from myopia_twin.treatment.ontology import ControlInput

warn_direct_legacy_import(
    direct_path="myopia_twin.model.dynamics",
    compat_path="myopia_twin.compat.legacy.model",
    v1_path="myopia_twin.model",
)



def _treatment_gain_mm_per_month(control: ControlInput, params: ModelParams) -> float:
    adherence = max(0.0, min(1.0, control.adherence))
    t = control.treatment_class

    if t == "atropine":
        return adherence * params.atropine_gain_per_percent * control.atropine_concentration_percent
    if t == "myopia_control_spectacles":
        return adherence * params.spectacles_gain_mm_per_month
    if t == "multifocal_soft_cl":
        return adherence * params.soft_cl_gain_mm_per_month
    if t == "orthokeratology":
        return adherence * params.orthok_gain_mm_per_month
    if t == "combination":
        return adherence * (
            params.spectacles_gain_mm_per_month + params.combination_bonus_mm_per_month
        )
    return 0.0



def step(
    state: EyeState,
    control: ControlInput,
    params: ModelParams,
    parental_myopia_count: int = 0,
    dt_months: float = 1.0,
) -> EyeState:
    """Advance the deterministic twin by one time step.

    Notes
    -----
    This is a deliberately simple reference dynamic.
    It is meant for repository bootstrap and synthetic experiments, not clinical deployment.
    """

    age_effect = max(
        0.0,
        params.base_growth_mm_per_month
        - params.age_slowdown_per_year * max(state.age_years - 6.0, 0.0),
    )
    genetic_effect = max(0, parental_myopia_count) * params.parental_myopia_mm_per_month

    outdoor_effect = params.outdoor_protection_mm_per_month_per_hour * max(
        control.outdoor_hours_per_day - 2.0, 0.0
    )
    nearwork_effect = params.nearwork_penalty_mm_per_month_per_hour * max(
        control.nearwork_hours_per_day - 2.0, 0.0
    )
    tx_gain = _treatment_gain_mm_per_month(control, params)

    target_growth = max(
        0.0,
        age_effect + genetic_effect + nearwork_effect - outdoor_effect - tx_gain,
    )

    new_growth = (
        params.growth_drive_persistence * state.growth_drive_mm_per_month
        + (1.0 - params.growth_drive_persistence) * target_growth
    )

    optical_comp = 0.0
    if control.treatment_class in {
        "myopia_control_spectacles",
        "multifocal_soft_cl",
        "orthokeratology",
        "combination",
    }:
        optical_comp = params.optical_compensation_strength * max(control.adherence, 0.0)

    new_comp = (
        params.compensation_persistence * state.compensation_signal
        + (1.0 - params.compensation_persistence) * optical_comp
    )

    structural_growth = max(0.0, new_growth - params.compensation_to_growth_gain * new_comp)
    new_axial_length = state.axial_length_mm + structural_growth * dt_months

    treatment_offset = 0.0
    if control.treatment_class == "orthokeratology":
        treatment_offset = -0.15 * max(control.adherence, 0.0)

    new_refractive_offset = (
        params.refractive_offset_persistence * state.refractive_offset_D
        + params.refractive_offset_age_drift_D_per_year * (dt_months / 12.0)
        + treatment_offset
    )

    return EyeState(
        axial_length_mm=new_axial_length,
        refractive_offset_D=new_refractive_offset,
        growth_drive_mm_per_month=new_growth,
        compensation_signal=new_comp,
        age_years=state.age_years + dt_months / 12.0,
    )
