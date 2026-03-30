from __future__ import annotations

from importlib import import_module
from types import ModuleType

PUBLIC_API_PROFILE = "v1"
__version__ = "0.1.0"
V1_PUBLIC_NAMESPACES = (
    "cli",
    "config",
    "control",
    "experiments",
    "governance",
    "inference",
    "io",
    "model",
    "multimodal",
    "onset",
    "observation",
    "ortho_k",
    "population",
    "report",
    "synthetic",
)
COMPAT_NAMESPACES = ("compat.legacy",)

_PUBLIC_MODULES = {
    "cli": "myopia_twin.cli",
    "config": "myopia_twin.config",
    "control": "myopia_twin.control",
    "experiments": "myopia_twin.experiments",
    "governance": "myopia_twin.governance",
    "inference": "myopia_twin.inference",
    "io": "myopia_twin.io",
    "model": "myopia_twin.model",
    "multimodal": "myopia_twin.multimodal",
    "onset": "myopia_twin.onset",
    "observation": "myopia_twin.observation",
    "ortho_k": "myopia_twin.ortho_k",
    "population": "myopia_twin.population",
    "report": "myopia_twin.report",
    "synthetic": "myopia_twin.synthetic",
}


def __getattr__(name: str) -> ModuleType:
    if name in _PUBLIC_MODULES:
        module = import_module(_PUBLIC_MODULES[name])
        globals()[name] = module
        return module
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")


__all__ = [
    "PUBLIC_API_PROFILE",
    "__version__",
    "V1_PUBLIC_NAMESPACES",
    "COMPAT_NAMESPACES",
    *_PUBLIC_MODULES,
]
