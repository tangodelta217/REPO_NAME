from __future__ import annotations

import importlib
import warnings


def _import_direct_with_warnings(module_name: str) -> list[warnings.WarningMessage]:
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always", DeprecationWarning)
        module = importlib.import_module(module_name)
        importlib.reload(module)
    return caught


def test_direct_legacy_imports_emit_deprecation_warnings() -> None:
    direct_to_compat = {
        "myopia_twin.model.state": "myopia_twin.compat.legacy.model",
        "myopia_twin.model.dynamics": "myopia_twin.compat.legacy.model",
        "myopia_twin.model.observation": "myopia_twin.compat.legacy.model",
        "myopia_twin.inference.fit_individual": "myopia_twin.compat.legacy.inference",
        "myopia_twin.simulation.simulate": "myopia_twin.compat.legacy.simulation",
    }

    for module_name, compat_path in direct_to_compat.items():
        caught = _import_direct_with_warnings(module_name)
        assert any(
            module_name in str(item.message) and compat_path in str(item.message)
            for item in caught
        ), module_name


def test_compat_namespace_reexports_legacy_symbols_without_breaking_identity() -> None:
    from myopia_twin.compat.legacy.inference import initialize_state_from_baseline
    from myopia_twin.compat.legacy.model import (
        EyeState,
        ModelParams,
        observe_axial_length,
        observe_cycloplegic_se,
        step,
    )
    from myopia_twin.compat.legacy.simulation import simulate_path

    legacy_state = importlib.import_module("myopia_twin.model.state")
    legacy_dynamics = importlib.import_module("myopia_twin.model.dynamics")
    legacy_observation = importlib.import_module("myopia_twin.model.observation")
    legacy_fit = importlib.import_module("myopia_twin.inference.fit_individual")
    legacy_simulation = importlib.import_module("myopia_twin.simulation.simulate")

    assert EyeState is legacy_state.EyeState
    assert ModelParams is legacy_state.ModelParams
    assert step is legacy_dynamics.step
    assert observe_axial_length is legacy_observation.observe_axial_length
    assert observe_cycloplegic_se is legacy_observation.observe_cycloplegic_se
    assert initialize_state_from_baseline is legacy_fit.initialize_state_from_baseline
    assert simulate_path is legacy_simulation.simulate_path
