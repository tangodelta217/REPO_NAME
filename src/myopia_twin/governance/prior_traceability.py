from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
import json
from pathlib import Path
from typing import Any

_REPO_ROOT = Path(__file__).resolve().parents[3]
PRIMARY_PROVENANCE_PATH = _REPO_ROOT / "data/priors/frozen_population_v1_provenance.json"
LEGACY_COMPAT_PROVENANCE_PATH = _REPO_ROOT / "data/priors/frozen_population_v1.provenance.json"


@dataclass(frozen=True)
class ProvenanceSourceRef:
    path: str
    kind: str
    citation_key: str | None = None


@dataclass(frozen=True)
class PriorTraceabilityEntry:
    parameter_name: str
    json_pointer: str
    units: str
    truth_status: str
    why_frozen_now: str
    uncertainty_note: str
    source_type: str
    role: str
    value_snapshot: object | None
    source_json_pointers: tuple[str, ...]
    evidence_source: ProvenanceSourceRef | None
    design_source: ProvenanceSourceRef | None

    @property
    def source(self) -> ProvenanceSourceRef:
        if self.evidence_source is not None:
            return self.evidence_source
        if self.design_source is not None:
            return self.design_source
        raise ValueError(f"traceability entry has no source: {self.parameter_name}")


@dataclass(frozen=True)
class FrozenPopulationProvenanceManifest:
    contract_version: str
    prior_file: str
    legacy_compat_file: str | None
    prior_version: str
    time_base: dict[str, Any]
    required_entry_fields: tuple[str, ...]
    citation_registry: dict[str, dict[str, Any]]
    entries: tuple[PriorTraceabilityEntry, ...]

    def entry_by_name(self, parameter_name: str) -> PriorTraceabilityEntry:
        for entry in self.entries:
            if entry.parameter_name == parameter_name:
                return entry
        raise KeyError(parameter_name)


def _source_from_payload(payload: dict[str, Any] | None) -> ProvenanceSourceRef | None:
    if payload is None:
        return None
    return ProvenanceSourceRef(
        path=str(payload["path"]),
        kind=str(payload["kind"]),
        citation_key=None if payload.get("citation_key") is None else str(payload["citation_key"]),
    )


def required_prior_traceability_fields() -> tuple[str, ...]:
    payload = load_frozen_population_provenance_json()
    fields = payload.get("required_entry_fields", ())
    return tuple(str(item) for item in fields)


def resolve_prior_provenance_path() -> Path:
    if PRIMARY_PROVENANCE_PATH.exists():
        return PRIMARY_PROVENANCE_PATH
    if LEGACY_COMPAT_PROVENANCE_PATH.exists():
        return LEGACY_COMPAT_PROVENANCE_PATH
    raise FileNotFoundError("missing_frozen_population_provenance_manifest")


@lru_cache(maxsize=1)
def load_frozen_population_provenance_json() -> dict[str, Any]:
    return json.loads(resolve_prior_provenance_path().read_text(encoding="utf-8"))


@lru_cache(maxsize=1)
def load_frozen_population_provenance() -> FrozenPopulationProvenanceManifest:
    payload = load_frozen_population_provenance_json()
    entries = tuple(
        PriorTraceabilityEntry(
            parameter_name=str(item["parameter_name"]),
            json_pointer=str(item["json_pointer"]),
            units=str(item["units"]),
            truth_status=str(item["truth_status"]),
            why_frozen_now=str(item["why_frozen_now"]),
            uncertainty_note=str(item["uncertainty_note"]),
            source_type=str(item["source_type"]),
            role=str(item["role"]),
            value_snapshot=item.get("value_snapshot"),
            source_json_pointers=tuple(str(pointer) for pointer in item.get("source_json_pointers", ())),
            evidence_source=_source_from_payload(item.get("evidence_source")),
            design_source=_source_from_payload(item.get("design_source")),
        )
        for item in payload["entries"]
    )
    return FrozenPopulationProvenanceManifest(
        contract_version=str(payload["contract_version"]),
        prior_file=str(payload["prior_file"]),
        legacy_compat_file=(
            None if payload.get("legacy_compat_file") is None else str(payload["legacy_compat_file"])
        ),
        prior_version=str(payload["prior_version"]),
        time_base=dict(payload["time_base"]),
        required_entry_fields=tuple(str(item) for item in payload.get("required_entry_fields", ())),
        citation_registry={
            str(key): dict(value) for key, value in dict(payload.get("citation_registry", {})).items()
        },
        entries=entries,
    )


def get_prior_traceability_entry(parameter_name: str) -> PriorTraceabilityEntry:
    return load_frozen_population_provenance().entry_by_name(parameter_name)
