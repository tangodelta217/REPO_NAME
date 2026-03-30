from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
import json
from pathlib import Path
from typing import Any

_REPO_ROOT = Path(__file__).resolve().parents[3]
FROZEN_POPULATION_LINEAGE_PATH = _REPO_ROOT / "data/priors/frozen_population_v1_lineage.json"
FROZEN_RUNTIME_TERMS_LINEAGE_PATH = _REPO_ROOT / "data/priors/frozen_runtime_terms_v1_lineage.json"


@dataclass(frozen=True)
class LineageSourceRef:
    path: str
    kind: str
    citation_key: str | None = None


@dataclass(frozen=True)
class PriorLineageEntry:
    symbol_or_json_path: str
    current_value: object | None
    units: str
    time_basis: str
    statement_class: str
    source_type: str
    source_ref_or_design_ref: LineageSourceRef
    why_frozen_now: str
    uncertainty_note: str
    runtime_consumers: tuple[str, ...]
    canonical_reading: str
    forbidden_reading: str
    semantic_name: str | None = None
    alias_json_paths: tuple[str, ...] = ()
    evidence_backing_status: str | None = None

    def matches(self, identifier: str) -> bool:
        if identifier == self.symbol_or_json_path:
            return True
        if self.semantic_name is not None and identifier == self.semantic_name:
            return True
        return identifier in self.alias_json_paths


@dataclass(frozen=True)
class PriorLineageManifest:
    contract_version: str
    scope: str
    required_entry_fields: tuple[str, ...]
    entries: tuple[PriorLineageEntry, ...]
    prior_file: str | None = None
    time_base: dict[str, Any] | None = None

    def entry_by_identifier(self, identifier: str) -> PriorLineageEntry:
        for entry in self.entries:
            if entry.matches(identifier):
                return entry
        raise KeyError(identifier)


def _load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _source_ref_from_payload(payload: dict[str, Any]) -> LineageSourceRef:
    return LineageSourceRef(
        path=str(payload["path"]),
        kind=str(payload["kind"]),
        citation_key=None if payload.get("citation_key") is None else str(payload["citation_key"]),
    )


def _entry_from_payload(item: dict[str, Any]) -> PriorLineageEntry:
    return PriorLineageEntry(
        symbol_or_json_path=str(item["symbol_or_json_path"]),
        current_value=item.get("current_value"),
        units=str(item["units"]),
        time_basis=str(item["time_basis"]),
        statement_class=str(item["statement_class"]),
        source_type=str(item["source_type"]),
        source_ref_or_design_ref=_source_ref_from_payload(dict(item["source_ref_or_design_ref"])),
        why_frozen_now=str(item["why_frozen_now"]),
        uncertainty_note=str(item["uncertainty_note"]),
        runtime_consumers=tuple(str(value) for value in item.get("runtime_consumers", ())),
        canonical_reading=str(item["canonical_reading"]),
        forbidden_reading=str(item["forbidden_reading"]),
        semantic_name=None if item.get("semantic_name") is None else str(item["semantic_name"]),
        alias_json_paths=tuple(str(value) for value in item.get("alias_json_paths", ())),
        evidence_backing_status=(
            None if item.get("evidence_backing_status") is None else str(item["evidence_backing_status"])
        ),
    )


def _manifest_from_payload(payload: dict[str, Any]) -> PriorLineageManifest:
    return PriorLineageManifest(
        contract_version=str(payload["contract_version"]),
        scope=str(payload["scope"]),
        required_entry_fields=tuple(str(value) for value in payload.get("required_entry_fields", ())),
        entries=tuple(_entry_from_payload(dict(item)) for item in payload["entries"]),
        prior_file=None if payload.get("prior_file") is None else str(payload["prior_file"]),
        time_base=None if payload.get("time_base") is None else dict(payload["time_base"]),
    )


@lru_cache(maxsize=1)
def load_frozen_population_lineage_json() -> dict[str, Any]:
    return _load_json(FROZEN_POPULATION_LINEAGE_PATH)


@lru_cache(maxsize=1)
def load_frozen_runtime_terms_lineage_json() -> dict[str, Any]:
    return _load_json(FROZEN_RUNTIME_TERMS_LINEAGE_PATH)


@lru_cache(maxsize=1)
def load_frozen_population_lineage() -> PriorLineageManifest:
    return _manifest_from_payload(load_frozen_population_lineage_json())


@lru_cache(maxsize=1)
def load_frozen_runtime_terms_lineage() -> PriorLineageManifest:
    return _manifest_from_payload(load_frozen_runtime_terms_lineage_json())


def required_prior_lineage_fields() -> tuple[str, ...]:
    population_fields = load_frozen_population_lineage().required_entry_fields
    runtime_fields = load_frozen_runtime_terms_lineage().required_entry_fields
    if population_fields != runtime_fields:
        raise ValueError("population_and_runtime_lineage_required_fields_mismatch")
    return population_fields


def all_prior_lineage_entries() -> tuple[PriorLineageEntry, ...]:
    return load_frozen_population_lineage().entries + load_frozen_runtime_terms_lineage().entries


def get_prior_lineage_entry(identifier: str) -> PriorLineageEntry:
    for manifest in (
        load_frozen_population_lineage(),
        load_frozen_runtime_terms_lineage(),
    ):
        try:
            return manifest.entry_by_identifier(identifier)
        except KeyError:
            continue
    raise KeyError(identifier)
