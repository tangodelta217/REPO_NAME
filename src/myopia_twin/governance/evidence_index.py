from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
import json
from pathlib import Path
from typing import Any

_REPO_ROOT = Path(__file__).resolve().parents[3]
CREDIBILITY_EVIDENCE_INDEX_PATH = _REPO_ROOT / "data" / "contracts" / "credibility_evidence_index_v1.json"


@dataclass(frozen=True)
class CredibilityEvidenceEntry:
    item_id: str
    category: str
    scope: str
    status: str
    supporting_artifacts: tuple[str, ...]
    supporting_tests: tuple[str, ...]
    machine_readable_sources: tuple[str, ...]
    human_readable_sources: tuple[str, ...]
    blocked_claims: tuple[str, ...]
    known_residuals: tuple[str, ...]
    last_verified_by_prompt: str
    next_recommended_action: str


@dataclass(frozen=True)
class CredibilityEvidenceIndex:
    contract_version: str
    evaluated_on: str
    release_scope: str
    source_posture_contract_version: str
    last_verified_by_prompt: str
    required_entry_fields: tuple[str, ...]
    entries: tuple[CredibilityEvidenceEntry, ...]

    def entry_by_id(self, item_id: str) -> CredibilityEvidenceEntry:
        for entry in self.entries:
            if entry.item_id == item_id:
                return entry
        raise KeyError(item_id)


def _load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _entry_from_payload(payload: dict[str, Any]) -> CredibilityEvidenceEntry:
    return CredibilityEvidenceEntry(
        item_id=str(payload["item_id"]),
        category=str(payload["category"]),
        scope=str(payload["scope"]),
        status=str(payload["status"]),
        supporting_artifacts=tuple(str(value) for value in payload.get("supporting_artifacts", ())),
        supporting_tests=tuple(str(value) for value in payload.get("supporting_tests", ())),
        machine_readable_sources=tuple(str(value) for value in payload.get("machine_readable_sources", ())),
        human_readable_sources=tuple(str(value) for value in payload.get("human_readable_sources", ())),
        blocked_claims=tuple(str(value) for value in payload.get("blocked_claims", ())),
        known_residuals=tuple(str(value) for value in payload.get("known_residuals", ())),
        last_verified_by_prompt=str(payload["last_verified_by_prompt"]),
        next_recommended_action=str(payload["next_recommended_action"]),
    )


@lru_cache(maxsize=1)
def load_credibility_evidence_index_json() -> dict[str, Any]:
    return _load_json(CREDIBILITY_EVIDENCE_INDEX_PATH)


@lru_cache(maxsize=1)
def load_credibility_evidence_index() -> CredibilityEvidenceIndex:
    payload = load_credibility_evidence_index_json()
    return CredibilityEvidenceIndex(
        contract_version=str(payload["contract_version"]),
        evaluated_on=str(payload["evaluated_on"]),
        release_scope=str(payload["release_scope"]),
        source_posture_contract_version=str(payload["source_posture_contract_version"]),
        last_verified_by_prompt=str(payload["last_verified_by_prompt"]),
        required_entry_fields=tuple(str(value) for value in payload.get("required_entry_fields", ())),
        entries=tuple(_entry_from_payload(dict(item)) for item in payload["entries"]),
    )


def required_credibility_evidence_fields() -> tuple[str, ...]:
    return load_credibility_evidence_index().required_entry_fields


def get_credibility_evidence_entry(item_id: str) -> CredibilityEvidenceEntry:
    return load_credibility_evidence_index().entry_by_id(item_id)


def credibility_entries_by_category(category: str) -> tuple[CredibilityEvidenceEntry, ...]:
    return tuple(
        entry for entry in load_credibility_evidence_index().entries if entry.category == category
    )
