from __future__ import annotations

from importlib import import_module
from types import ModuleType

__all__ = ["inference", "model", "simulation"]

_LEGACY_MODULES = {
    "inference": "myopia_twin.compat.legacy.inference",
    "model": "myopia_twin.compat.legacy.model",
    "simulation": "myopia_twin.compat.legacy.simulation",
}


def __getattr__(name: str) -> ModuleType:
    if name in _LEGACY_MODULES:
        module = import_module(_LEGACY_MODULES[name])
        globals()[name] = module
        return module
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
