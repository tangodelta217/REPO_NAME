from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
import json
from pathlib import Path
from typing import Any

_REPO_ROOT = Path(__file__).resolve().parents[3]
P1_CLAIM_CROSSWALK_PATH = _REPO_ROOT / "data" / "contracts" / "p1_claim_crosswalk_v1.json"


@dataclass(frozen=True)
class P1ClaimCrosswalkEntry:
    claim_id: str
    category: str
    paper_section_or_table: str
    truth_status: str
    repo_artifacts: tuple[str, ...]
    runtime_enforcement: tuple[str, ...]
    supporting_tests: tuple[str, ...]
    residual_risks: tuple[str, ...]
    manuscript_language_to_keep: tuple[str, ...]
    manuscript_language_to_avoid: tuple[str, ...]


@dataclass(frozen=True)
class P1ClaimCrosswalk:
    contract_version: str
    evaluated_on: str
    paper_source: str
    artifact_index_contract: str
    last_verified_by_prompt: str
    required_entry_fields: tuple[str, ...]
    truth_status_vocabulary: tuple[str, ...]
    items: tuple[P1ClaimCrosswalkEntry, ...]

    def entry_by_id(self, claim_id: str) -> P1ClaimCrosswalkEntry:
        for entry in self.items:
            if entry.claim_id == claim_id:
                return entry
        raise KeyError(claim_id)


def _load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _entry_from_payload(payload: dict[str, Any]) -> P1ClaimCrosswalkEntry:
    return P1ClaimCrosswalkEntry(
        claim_id=str(payload["claim_id"]),
        category=str(payload["category"]),
        paper_section_or_table=str(payload["paper_section_or_table"]),
        truth_status=str(payload["truth_status"]),
        repo_artifacts=tuple(str(value) for value in payload.get("repo_artifacts", ())),
        runtime_enforcement=tuple(str(value) for value in payload.get("runtime_enforcement", ())),
        supporting_tests=tuple(str(value) for value in payload.get("supporting_tests", ())),
        residual_risks=tuple(str(value) for value in payload.get("residual_risks", ())),
        manuscript_language_to_keep=tuple(str(value) for value in payload.get("manuscript_language_to_keep", ())),
        manuscript_language_to_avoid=tuple(str(value) for value in payload.get("manuscript_language_to_avoid", ())),
    )


@lru_cache(maxsize=1)
def load_p1_claim_crosswalk_json() -> dict[str, Any]:
    return _load_json(P1_CLAIM_CROSSWALK_PATH)


@lru_cache(maxsize=1)
def load_p1_claim_crosswalk() -> P1ClaimCrosswalk:
    payload = load_p1_claim_crosswalk_json()
    return P1ClaimCrosswalk(
        contract_version=str(payload["contract_version"]),
        evaluated_on=str(payload["evaluated_on"]),
        paper_source=str(payload["paper_source"]),
        artifact_index_contract=str(payload["artifact_index_contract"]),
        last_verified_by_prompt=str(payload["last_verified_by_prompt"]),
        required_entry_fields=tuple(str(value) for value in payload.get("required_entry_fields", ())),
        truth_status_vocabulary=tuple(str(value) for value in payload.get("truth_status_vocabulary", ())),
        items=tuple(_entry_from_payload(dict(item)) for item in payload["items"]),
    )


def required_p1_claim_crosswalk_fields() -> tuple[str, ...]:
    return load_p1_claim_crosswalk().required_entry_fields


def get_p1_claim_crosswalk_entry(claim_id: str) -> P1ClaimCrosswalkEntry:
    return load_p1_claim_crosswalk().entry_by_id(claim_id)


def p1_claim_entries_by_category(category: str) -> tuple[P1ClaimCrosswalkEntry, ...]:
    return tuple(entry for entry in load_p1_claim_crosswalk().items if entry.category == category)
