from __future__ import annotations

import importlib
import warnings
from types import ModuleType


def warn_direct_legacy_import(
    *,
    direct_path: str,
    compat_path: str,
    v1_path: str | None = None,
) -> None:
    message = (
        f"{direct_path} is a legacy bootstrap import kept only for compatibility and "
        f"remains outside v1 certification. Use {compat_path} for explicit legacy compatibility."
    )
    if v1_path is not None:
        message += f" Use {v1_path} for the canonical v1 public API."
    warnings.warn(message, DeprecationWarning, stacklevel=2)


def import_legacy_module(module_path: str) -> ModuleType:
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", DeprecationWarning)
        return importlib.import_module(module_path)
