from myopia_twin._legacy import import_legacy_module

_simulate = import_legacy_module("myopia_twin.simulation.simulate")

simulate_path = _simulate.simulate_path

__all__ = ["simulate_path"]
