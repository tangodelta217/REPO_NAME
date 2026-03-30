from myopia_twin._legacy import import_legacy_module

_state = import_legacy_module("myopia_twin.model.state")
_dynamics = import_legacy_module("myopia_twin.model.dynamics")
_observation = import_legacy_module("myopia_twin.model.observation")

EyeState = _state.EyeState
ModelParams = _state.ModelParams
observe_axial_length = _observation.observe_axial_length
observe_cycloplegic_se = _observation.observe_cycloplegic_se
step = _dynamics.step

__all__ = [
    "EyeState",
    "ModelParams",
    "observe_axial_length",
    "observe_cycloplegic_se",
    "step",
]
