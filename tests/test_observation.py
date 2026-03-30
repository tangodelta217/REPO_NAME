from myopia_twin.model.observation import observe_axial_length, observe_cycloplegic_se
from myopia_twin.model.state import EyeState, ModelParams



def test_observe_axial_length_returns_state_value():
    state = EyeState(
        axial_length_mm=24.1,
        refractive_offset_D=0.0,
        growth_drive_mm_per_month=0.02,
        compensation_signal=0.0,
        age_years=9.0,
    )
    assert observe_axial_length(state) == 24.1



def test_more_axial_length_means_more_myopic_prediction():
    params = ModelParams()
    state_short = EyeState(
        axial_length_mm=23.2,
        refractive_offset_D=0.0,
        growth_drive_mm_per_month=0.02,
        compensation_signal=0.0,
        age_years=9.0,
    )
    state_long = EyeState(
        axial_length_mm=24.2,
        refractive_offset_D=0.0,
        growth_drive_mm_per_month=0.02,
        compensation_signal=0.0,
        age_years=9.0,
    )
    assert observe_cycloplegic_se(state_long, params) < observe_cycloplegic_se(state_short, params)
