from __future__ import annotations

from functools import lru_cache
import json
from pathlib import Path
from typing import Any


def _default_alias_path() -> Path:
    return Path(__file__).resolve().parents[3] / "config" / "field_aliases_v1.json"


@lru_cache(maxsize=1)
def load_field_aliases_config() -> dict[str, Any]:
    return json.loads(_default_alias_path().read_text(encoding="utf-8"))


def aliases_for_scope(scope: str) -> dict[str, dict[str, Any]]:
    config = load_field_aliases_config()
    scopes = config["aliases_by_scope"]
    payload = scopes.get(scope, {})
    if not isinstance(payload, dict):
        raise ValueError(f"field alias scope {scope!r} must map to an object")
    return payload


def deprecated_aliases(scope: str, canonical_name: str) -> tuple[str, ...]:
    entry = aliases_for_scope(scope).get(canonical_name)
    if entry is None:
        return ()
    aliases = entry.get("deprecated_aliases", [])
    return tuple(alias for alias in aliases if isinstance(alias, str))


def canonical_name(scope: str, legacy_name: str) -> str | None:
    for resolved_name, entry in aliases_for_scope(scope).items():
        aliases = entry.get("deprecated_aliases", [])
        if legacy_name in aliases:
            return resolved_name
    return None
