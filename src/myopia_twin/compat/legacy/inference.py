from myopia_twin._legacy import import_legacy_module

_fit_individual = import_legacy_module("myopia_twin.inference.fit_individual")

initialize_state_from_baseline = _fit_individual.initialize_state_from_baseline

__all__ = ["initialize_state_from_baseline"]
