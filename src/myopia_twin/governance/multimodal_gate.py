from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
import json
from pathlib import Path
from typing import Any

_REPO_ROOT = Path(__file__).resolve().parents[3]
MULTIMODAL_TRANSLATOR_GATE_STATUS_PATH = (
    _REPO_ROOT / "data" / "contracts" / "multimodal_translator_gate_status_v2.json"
)


@dataclass(frozen=True)
class MultimodalTranslatorGateStatus:
    contract_version: str
    evaluated_on: str
    prior_status: str
    supersession_reading: str
    status: str
    remaining_missing_preconditions: tuple[str, ...]
    allowed_outputs: tuple[str, ...]
    prohibited_outputs: tuple[str, ...]
    required_runtime_boundaries: tuple[str, ...]
    preferred_first_examples: tuple[str, ...]
    open_residuals_after_gate_open: tuple[str, ...]
    next_recommended_action: str

    @property
    def authorized_research_only(self) -> bool:
        return self.status == "authorized_research_only"

    def translator_type_allowed(self, translator_type: str) -> bool:
        payload = load_multimodal_translator_gate_status_json()["allowed_translator_types"]
        return bool(payload.get(translator_type, False))


def _load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


@lru_cache(maxsize=1)
def load_multimodal_translator_gate_status_json() -> dict[str, Any]:
    return _load_json(MULTIMODAL_TRANSLATOR_GATE_STATUS_PATH)


@lru_cache(maxsize=1)
def load_multimodal_translator_gate_status() -> MultimodalTranslatorGateStatus:
    payload = load_multimodal_translator_gate_status_json()
    supersedes = payload["supersedes"]
    return MultimodalTranslatorGateStatus(
        contract_version=str(payload["contract_version"]),
        evaluated_on=str(payload["evaluated_on"]),
        prior_status=str(supersedes["prior_status"]),
        supersession_reading=str(supersedes["supersession_reading"]),
        status=str(payload["status"]),
        remaining_missing_preconditions=tuple(
            str(value) for value in payload.get("remaining_missing_preconditions", ())
        ),
        allowed_outputs=tuple(str(value) for value in payload.get("allowed_outputs", ())),
        prohibited_outputs=tuple(str(value) for value in payload.get("prohibited_outputs", ())),
        required_runtime_boundaries=tuple(
            str(value) for value in payload.get("required_runtime_boundaries", ())
        ),
        preferred_first_examples=tuple(
            str(value) for value in payload.get("preferred_first_examples", ())
        ),
        open_residuals_after_gate_open=tuple(
            str(value) for value in payload.get("open_residuals_after_gate_open", ())
        ),
        next_recommended_action=str(payload["next_recommended_action"]),
    )


def multimodal_raw_translator_status() -> str:
    return load_multimodal_translator_gate_status().status


def multimodal_raw_translator_authorized() -> bool:
    return load_multimodal_translator_gate_status().authorized_research_only


def multimodal_translator_type_allowed(translator_type: str) -> bool:
    return load_multimodal_translator_gate_status().translator_type_allowed(translator_type)
