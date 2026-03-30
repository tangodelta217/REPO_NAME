from __future__ import annotations

from functools import lru_cache
import json
from pathlib import Path
from typing import Any

_REPO_ROOT = Path(__file__).resolve().parents[3]
RELEASE_POSTURE_STATUS_PATH = _REPO_ROOT / "data" / "contracts" / "release_posture_status_v1.json"
CONTEXT_OF_USE_REGISTRY_PATH = _REPO_ROOT / "data" / "contracts" / "context_of_use_registry_v1.json"


def _load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


@lru_cache(maxsize=1)
def load_release_posture_status() -> dict[str, Any]:
    return _load_json(RELEASE_POSTURE_STATUS_PATH)


@lru_cache(maxsize=1)
def load_context_of_use_registry() -> dict[str, Any]:
    return _load_json(CONTEXT_OF_USE_REGISTRY_PATH)


def remaining_p0_count() -> int:
    return int(load_release_posture_status()["remaining_p0_count"])


def blocker_status(blocker_id: str) -> dict[str, Any]:
    blockers = load_release_posture_status()["blockers"]
    return dict(blockers[blocker_id])


def optional_research_layers_unblocked() -> bool:
    gate = load_release_posture_status()["optional_research_layer_gate"]
    return bool(gate["p7_style_optional_layer_can_proceed"])


def context_of_use_entry(context_id: str) -> dict[str, Any]:
    contexts = load_context_of_use_registry()["contexts"]
    return dict(contexts[context_id])


def context_of_use_status(context_id: str) -> str:
    return str(context_of_use_entry(context_id)["status"])


def context_of_use_is_allowed(context_id: str) -> bool:
    return context_of_use_status(context_id) == "allowed"
