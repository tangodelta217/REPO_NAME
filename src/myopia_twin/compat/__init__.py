from __future__ import annotations

from importlib import import_module
from types import ModuleType

__all__ = ["legacy"]


def __getattr__(name: str) -> ModuleType:
    if name == "legacy":
        module = import_module("myopia_twin.compat.legacy")
        globals()[name] = module
        return module
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
