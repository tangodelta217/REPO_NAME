from __future__ import annotations

import json
from pathlib import Path
from typing import Any


LEGACY_RESIDUAL_STATUS_PATH = (
    Path(__file__).resolve().parents[3] / "data" / "contracts" / "legacy_residual_status_v1.json"
)


def load_legacy_residual_status() -> dict[str, Any]:
    return json.loads(LEGACY_RESIDUAL_STATUS_PATH.read_text(encoding="utf-8"))


def legacy_residual_entry(residual_id: str) -> dict[str, Any]:
    payload = load_legacy_residual_status()
    residuals = payload.get("residuals")
    if not isinstance(residuals, dict) or residual_id not in residuals:
        raise KeyError(f"unknown_legacy_residual:{residual_id}")
    entry = residuals[residual_id]
    if not isinstance(entry, dict):
        raise ValueError(f"legacy_residual_entry_invalid:{residual_id}")
    return entry


def classified_legacy_paths(classification: str) -> tuple[str, ...]:
    payload = load_legacy_residual_status()
    results: list[str] = []
    residuals = payload.get("residuals")
    if not isinstance(residuals, dict):
        raise ValueError("legacy_residual_status_invalid:residuals_not_dict")
    for entry in residuals.values():
        if not isinstance(entry, dict):
            continue
        for path_entry in entry.get("classified_paths", []):
            if not isinstance(path_entry, dict):
                continue
            if path_entry.get("classification") == classification and isinstance(path_entry.get("path"), str):
                results.append(path_entry["path"])
    return tuple(sorted(results))
