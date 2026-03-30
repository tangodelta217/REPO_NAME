from __future__ import annotations

import csv
from dataclasses import dataclass
from functools import lru_cache
from hashlib import sha256
import json
import os
from pathlib import Path
from typing import Any, Literal

from jsonschema import Draft7Validator
from jsonschema.exceptions import SchemaError

ArtifactValidationState = Literal[
    "valid",
    "missing_artifact",
    "not_run",
    "insufficient_evidence",
]

_SCHEMA_ROOT = Path(__file__).resolve().parent / "schemas"
ARTIFACT_BUNDLE_PROVENANCE_FILENAME = "artifact_bundle_provenance.json"
_JSON_SCHEMA_FILES = {
    "bootstrap_settings_manifest": "manifests/bootstrap_settings_manifest.schema.json",
    "profile_likelihood_settings_manifest": "manifests/profile_likelihood_settings_manifest.schema.json",
    "treatment_provenance_manifest": "manifests/treatment_provenance_manifest.schema.json",
    "replay_design_manifest": "manifests/replay_design_manifest.schema.json",
    "synthetic_truth_manifest": "manifests/synthetic_truth_manifest.schema.json",
}
_CSV_SCHEMA_FILES = {
    "al_forecast_metrics": "tables/al_forecast_metrics.schema.json",
    "se_forecast_metrics": "tables/se_forecast_metrics.schema.json",
    "low_confidence_summary": "tables/low_confidence_summary.schema.json",
    "identifiability_summary": "tables/identifiability_summary.schema.json",
    "ranking_stability_table": "tables/ranking_stability_table.schema.json",
    "ranking_block_reasons": "tables/ranking_block_reasons.schema.json",
    "parameter_recovery_error": "tables/parameter_recovery_error.schema.json",
    "synthetic_recovery_results": "tables/synthetic_recovery_results.schema.json",
    "recovery_block_reasons": "tables/recovery_block_reasons.schema.json",
}
_PROVENANCE_SCHEMA_FILE = "provenance/paper2_artifact_bundle_provenance.schema.json"
_BUNDLE_REGISTRY_FILE = "bundles/paper2_bundle_contract_registry.json"
_BUNDLE_REGISTRY_SCHEMA_FILE = "bundles/paper2_bundle_contract_registry.schema.json"
_COLLECTION_SCHEMA_FILE = "collections/paper2_acceptance_input_collection.schema.json"
_LINEAGE_SCHEMA_FILE = "collections/paper2_acceptance_lineage.schema.json"
PAPER2_ACCEPTANCE_INPUT_MANIFEST_FILENAME = "paper2_acceptance_input_manifest.json"
PAPER2_ACCEPTANCE_LINEAGE_MANIFEST_FILENAME = "paper2_acceptance_lineage_manifest.json"
_COLLECTION_BUNDLE_SLOTS = (
    "analysis_bundle",
    "ranking_bundle",
    "synthetic_recovery_bundle",
)


@dataclass(frozen=True)
class JsonContract:
    artifact_kind: str
    contract_id: str
    schema_id: str
    schema_version: str
    schema_path: str
    schema: dict[str, Any]
    expected_contract_version: str | None = None


@dataclass(frozen=True)
class CsvContract:
    artifact_kind: str
    contract_id: str
    schema_id: str
    schema_version: str
    schema_path: str
    required_columns: tuple[str, ...]
    integer_columns: tuple[str, ...] = ()
    float_columns: tuple[str, ...] = ()
    enum_columns: dict[str, tuple[str, ...]] | None = None
    unique_by: tuple[str, ...] | None = None
    expected_metric: str | None = None
    allow_extra_columns: bool = True


@dataclass(frozen=True)
class ProvenanceContract:
    artifact_kind: str
    contract_id: str
    schema_id: str
    schema_version: str
    schema_path: str
    schema: dict[str, Any]
    expected_provenance_contract_version: str


@dataclass(frozen=True)
class BundleArtifactSpec:
    artifact_kind: str
    role: str
    required: bool
    relative_path: str
    expected_schema_id: str
    expected_schema_version: str
    provenance_required: bool


@dataclass(frozen=True)
class BundleContract:
    bundle_kind: str
    bundle_contract_id: str
    bundle_contract_version: str
    schema_id: str
    schema_version: str
    schema_path: str
    provenance_sidecar_filename: str
    consumer_scope: str
    allowed_producer_ids: tuple[str, ...]
    required_output_artifacts: tuple[BundleArtifactSpec, ...]
    optional_output_artifacts: tuple[BundleArtifactSpec, ...]
    allow_extra_unconsumed_outputs: bool


@dataclass(frozen=True)
class BundleContractReference:
    bundle_kind: str
    bundle_contract_id: str
    bundle_contract_version: str
    schema_id: str
    schema_version: str
    schema_path: str


@dataclass(frozen=True)
class CollectionContractReference:
    collection_contract_id: str
    collection_contract_version: str
    collection_kind: str
    schema_id: str
    schema_version: str
    schema_path: str


@dataclass(frozen=True)
class LineageContractReference:
    lineage_contract_id: str
    lineage_contract_version: str
    schema_id: str
    schema_version: str
    schema_path: str


@dataclass(frozen=True)
class BundleRegistryEntry:
    bundle_contract_id: str
    bundle_contract_version: str
    schema_id: str
    schema_version: str
    schema_relative_path: str
    bundle_kind: str
    allowed_producer_ids: tuple[str, ...]


@dataclass(frozen=True)
class BundleRegistry:
    registry_id: str
    registry_version: str
    schema_id: str
    schema_version: str
    schema_path: str
    entries: tuple[BundleRegistryEntry, ...]


@dataclass(frozen=True)
class ArtifactSchemaReference:
    artifact_kind: str
    contract_id: str
    schema_id: str
    schema_version: str
    schema_path: str


@dataclass(frozen=True)
class BundleContractResult:
    bundle_root: str
    bundle_kind: str | None
    bundle_contract_id: str | None
    bundle_contract_version: str | None
    bundle_schema_id: str | None
    bundle_schema_version: str | None
    bundle_schema_path: str | None
    producer_id: str | None
    producer_version: str | None
    run_id: str | None
    source_revision_state: str | None
    validation_state: ArtifactValidationState
    validation_result: str
    failure_reason: str | None
    required_artifacts_status: dict[str, str]
    producer_compatibility_state: str | None = None

    @property
    def valid(self) -> bool:
        return self.validation_state == "valid"

    def summary_fragment(self) -> str:
        parts = [
            f"bundle_root={self.bundle_root}",
            f"bundle_kind={self.bundle_kind or 'missing'}",
            f"bundle_contract_id={self.bundle_contract_id or 'missing'}",
            f"bundle_contract_version={self.bundle_contract_version or 'missing'}",
            f"bundle_schema_id={self.bundle_schema_id or 'missing'}",
            f"bundle_schema_version={self.bundle_schema_version or 'missing'}",
            f"bundle_schema_path={self.bundle_schema_path or 'missing'}",
            f"bundle_validation={self.validation_state}",
            f"bundle_result={self.validation_result}",
        ]
        if self.producer_id is not None:
            parts.append(f"bundle_producer_id={self.producer_id}")
        if self.producer_version is not None:
            parts.append(f"bundle_producer_version={self.producer_version}")
        if self.run_id is not None:
            parts.append(f"bundle_run_id={self.run_id}")
        if self.source_revision_state is not None:
            parts.append(f"bundle_source_revision_state={self.source_revision_state}")
        if self.producer_compatibility_state is not None:
            parts.append(f"producer_compatibility_state={self.producer_compatibility_state}")
        if self.required_artifacts_status:
            required_summary = ",".join(
                f"{kind}:{status}" for kind, status in sorted(self.required_artifacts_status.items())
            )
            parts.append(f"required_artifacts_status={required_summary}")
        if self.failure_reason:
            parts.append(f"bundle_failure_reason={self.failure_reason}")
        return ";".join(parts)


@dataclass(frozen=True)
class CollectionContract:
    collection_contract_id: str
    expected_collection_contract_version: str
    collection_kind: str
    schema_id: str
    schema_version: str
    schema_path: str
    schema: dict[str, Any]


@dataclass(frozen=True)
class LineageContract:
    lineage_contract_id: str
    expected_lineage_contract_version: str
    schema_id: str
    schema_version: str
    schema_path: str
    schema: dict[str, Any]


@dataclass(frozen=True)
class CollectionContractResult:
    collection_root: str
    collection_contract_id: str | None
    collection_contract_version: str | None
    collection_kind: str | None
    layout_mode: str
    assembler_id: str | None
    assembler_version: str | None
    validation_state: ArtifactValidationState
    validation_result: str
    failure_reason: str | None
    bundle_slots_status: dict[str, str]

    @property
    def valid(self) -> bool:
        return self.validation_state == "valid"

    def summary_fragment(self) -> str:
        parts = [
            f"collection_root={self.collection_root}",
            f"collection_contract_id={self.collection_contract_id or 'missing'}",
            f"collection_contract_version={self.collection_contract_version or 'missing'}",
            f"collection_kind={self.collection_kind or 'missing'}",
            f"layout_mode={self.layout_mode}",
            f"collection_validation={self.validation_state}",
            f"collection_result={self.validation_result}",
        ]
        if self.assembler_id is not None:
            parts.append(f"assembler_id={self.assembler_id}")
        if self.assembler_version is not None:
            parts.append(f"assembler_version={self.assembler_version}")
        if self.bundle_slots_status:
            slot_summary = ",".join(
                f"{slot}:{status}" for slot, status in sorted(self.bundle_slots_status.items())
            )
            parts.append(f"bundle_slots_status={slot_summary}")
        if self.failure_reason:
            parts.append(f"collection_failure_reason={self.failure_reason}")
        return ";".join(parts)


@dataclass(frozen=True)
class CollectionLineageResult:
    collection_root: str
    lineage_contract_id: str | None
    lineage_contract_version: str | None
    run_family_id: str | None
    validation_state: ArtifactValidationState
    validation_result: str
    failure_reason: str | None
    coherence_assertions: dict[str, str]

    @property
    def valid(self) -> bool:
        return self.validation_state == "valid"

    def summary_fragment(self) -> str:
        parts = [
            f"lineage_contract_id={self.lineage_contract_id or 'missing'}",
            f"lineage_contract_version={self.lineage_contract_version or 'missing'}",
            f"run_family_id={self.run_family_id or 'missing'}",
            f"lineage_validation={self.validation_state}",
            f"lineage_result={self.validation_result}",
        ]
        if self.coherence_assertions:
            coherence_summary = ",".join(
                f"{key}:{value}" for key, value in sorted(self.coherence_assertions.items())
            )
            parts.append(f"coherence_assertions={coherence_summary}")
        if self.failure_reason:
            parts.append(f"lineage_failure_reason={self.failure_reason}")
        return ";".join(parts)


@dataclass(frozen=True)
class SchemaLoadFailure:
    schema_path: str
    validation_result: str
    failure_reason: str


@dataclass(frozen=True)
class ArtifactContractResult:
    artifact_kind: str
    contract_id: str
    schema_id: str | None
    schema_version: str | None
    schema_path: str | None
    path: str
    validation_state: ArtifactValidationState
    expected_contract_version: str | None
    read_contract_version: str | None
    validation_result: str
    failure_reason: str | None
    provenance_schema_id: str | None = None
    provenance_schema_version: str | None = None
    provenance_schema_path: str | None = None
    producer_id: str | None = None
    producer_version: str | None = None
    run_id: str | None = None
    generated_at_utc: str | None = None
    completed_at_utc: str | None = None
    source_revision_state: str | None = None
    output_sha256: str | None = None
    bundle_kind: str | None = None
    bundle_contract_id: str | None = None
    bundle_contract_version: str | None = None
    bundle_schema_id: str | None = None
    bundle_schema_version: str | None = None
    bundle_schema_path: str | None = None
    bundle_validation_state: ArtifactValidationState | None = None
    producer_compatibility_state: str | None = None
    collection_contract_id: str | None = None
    collection_contract_version: str | None = None
    collection_kind: str | None = None
    collection_layout_mode: str | None = None
    collection_validation_state: ArtifactValidationState | None = None
    lineage_contract_id: str | None = None
    lineage_contract_version: str | None = None
    run_family_id: str | None = None
    lineage_validation_state: ArtifactValidationState | None = None
    bundle_slot: str | None = None
    payload: dict[str, Any] | None = None
    rows: tuple[dict[str, str], ...] = ()

    @property
    def valid(self) -> bool:
        return self.validation_state == "valid"

    def summary_fragment(self) -> str:
        parts = [
            f"kind={self.artifact_kind}",
            f"contract_id={self.contract_id}",
            f"schema_id={self.schema_id or 'missing'}",
            f"schema_version={self.schema_version or 'missing'}",
            f"schema_path={self.schema_path or 'missing'}",
            f"path={self.path}",
            f"validation={self.validation_state}",
            f"result={self.validation_result}",
        ]
        if self.provenance_schema_id is not None:
            parts.append(f"provenance_schema_id={self.provenance_schema_id}")
            parts.append(f"provenance_schema_version={self.provenance_schema_version or 'missing'}")
            parts.append(f"provenance_schema_path={self.provenance_schema_path or 'missing'}")
        if self.producer_id is not None:
            parts.append(f"producer_id={self.producer_id}")
        if self.producer_version is not None:
            parts.append(f"producer_version={self.producer_version}")
        if self.run_id is not None:
            parts.append(f"run_id={self.run_id}")
        if self.generated_at_utc is not None:
            parts.append(f"generated_at_utc={self.generated_at_utc}")
        if self.source_revision_state is not None:
            parts.append(f"source_revision_state={self.source_revision_state}")
        if self.output_sha256 is not None:
            parts.append(f"output_sha256={self.output_sha256}")
        if self.bundle_contract_id is not None:
            parts.append(f"bundle_kind={self.bundle_kind or 'missing'}")
            parts.append(f"bundle_contract_id={self.bundle_contract_id}")
            parts.append(f"bundle_contract_version={self.bundle_contract_version or 'missing'}")
            parts.append(f"bundle_schema_id={self.bundle_schema_id or 'missing'}")
            parts.append(f"bundle_schema_version={self.bundle_schema_version or 'missing'}")
            parts.append(f"bundle_schema_path={self.bundle_schema_path or 'missing'}")
        if self.bundle_validation_state is not None:
            parts.append(f"bundle_validation={self.bundle_validation_state}")
        if self.producer_compatibility_state is not None:
            parts.append(f"producer_compatibility_state={self.producer_compatibility_state}")
        if self.collection_contract_id is not None:
            parts.append(f"collection_contract_id={self.collection_contract_id}")
            parts.append(f"collection_contract_version={self.collection_contract_version or 'missing'}")
            parts.append(f"collection_kind={self.collection_kind or 'missing'}")
            parts.append(f"collection_layout_mode={self.collection_layout_mode or 'missing'}")
        if self.collection_validation_state is not None:
            parts.append(f"collection_validation={self.collection_validation_state}")
        if self.lineage_contract_id is not None:
            parts.append(f"lineage_contract_id={self.lineage_contract_id}")
            parts.append(f"lineage_contract_version={self.lineage_contract_version or 'missing'}")
        if self.run_family_id is not None:
            parts.append(f"run_family_id={self.run_family_id}")
        if self.lineage_validation_state is not None:
            parts.append(f"lineage_validation={self.lineage_validation_state}")
        if self.bundle_slot is not None:
            parts.append(f"bundle_slot={self.bundle_slot}")
        if self.read_contract_version is not None:
            parts.append(f"contract_version={self.read_contract_version}")
        elif self.expected_contract_version is not None:
            parts.append("contract_version=missing")
        if self.failure_reason:
            parts.append(f"failure_reason={self.failure_reason}")
        return ";".join(parts)


@dataclass(frozen=True)
class AcceptanceArtifactBundle:
    collection: CollectionContractResult
    lineage: CollectionLineageResult
    analysis_bundle: BundleContractResult
    ranking_bundle: BundleContractResult
    synthetic_recovery_bundle: BundleContractResult
    bootstrap_settings_manifest: ArtifactContractResult
    profile_likelihood_settings_manifest: ArtifactContractResult
    al_forecast_metrics: ArtifactContractResult
    se_forecast_metrics: ArtifactContractResult
    low_confidence_summary: ArtifactContractResult
    identifiability_summary: ArtifactContractResult
    ranking_stability_table: ArtifactContractResult
    ranking_block_reasons: ArtifactContractResult
    treatment_provenance_manifest: ArtifactContractResult
    parameter_recovery_error: ArtifactContractResult
    synthetic_recovery_results: ArtifactContractResult
    recovery_block_reasons: ArtifactContractResult
    replay_design_manifest: ArtifactContractResult
    synthetic_truth_manifest: ArtifactContractResult


def clear_schema_contract_caches() -> None:
    _load_json_contract.cache_clear()
    _load_csv_contract.cache_clear()
    _load_provenance_contract.cache_clear()
    _load_bundle_registry.cache_clear()
    _load_bundle_contract.cache_clear()
    _bundle_registry_entries_by_kind.cache_clear()
    _known_consumed_relative_paths.cache_clear()
    _load_collection_contract.cache_clear()
    _load_lineage_contract.cache_clear()


def _schema_path(relative_path: str) -> Path:
    return _SCHEMA_ROOT / relative_path


def _sha256_file(path: Path) -> str:
    digest = sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _sha256_bytes(data: bytes) -> str:
    return sha256(data).hexdigest()


def _canonical_json_bytes(payload: dict[str, Any]) -> bytes:
    return (json.dumps(payload, ensure_ascii=False, separators=(",", ":"), sort_keys=True)).encode("utf-8")


def _read_schema_document(relative_path: str) -> tuple[dict[str, Any] | None, SchemaLoadFailure | None]:
    schema_path = _schema_path(relative_path)
    if not schema_path.exists():
        return None, SchemaLoadFailure(
            schema_path=str(schema_path),
            validation_result="schema_missing",
            failure_reason="schema_file_not_found",
        )
    try:
        payload = json.loads(schema_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return None, SchemaLoadFailure(
            schema_path=str(schema_path),
            validation_result="schema_load_failed",
            failure_reason=f"json_decode_error:{exc.msg}",
        )
    if not isinstance(payload, dict):
        return None, SchemaLoadFailure(
            schema_path=str(schema_path),
            validation_result="schema_invalid",
            failure_reason="schema_document_not_object",
        )
    return payload, None


def _validate_draft7_schema(
    document: dict[str, Any],
    *,
    schema_relative_path: str,
) -> SchemaLoadFailure | None:
    try:
        Draft7Validator.check_schema(document)
    except SchemaError as exc:
        return SchemaLoadFailure(
            schema_path=str(_schema_path(schema_relative_path)),
            validation_result="schema_invalid",
            failure_reason=f"schema_error:{exc.message}",
        )
    return None


def _string_tuple(document: dict[str, Any], key: str) -> tuple[str, ...] | None:
    value = document.get(key)
    if value is None:
        return None
    if not isinstance(value, list) or not all(isinstance(item, str) for item in value):
        return None
    return tuple(value)


def _enum_mapping(document: dict[str, Any], key: str) -> dict[str, tuple[str, ...]] | None:
    value = document.get(key)
    if value is None:
        return {}
    if not isinstance(value, dict):
        return None
    enum_mapping: dict[str, tuple[str, ...]] = {}
    for column, options in value.items():
        if not isinstance(column, str) or not isinstance(options, list) or not all(
            isinstance(item, str) for item in options
        ):
            return None
        enum_mapping[column] = tuple(options)
    return enum_mapping


def get_artifact_schema_reference(artifact_kind: str) -> ArtifactSchemaReference:
    if artifact_kind in _JSON_SCHEMA_FILES:
        contract, failure = _load_json_contract(artifact_kind)
    elif artifact_kind in _CSV_SCHEMA_FILES:
        contract, failure = _load_csv_contract(artifact_kind)
    else:
        raise KeyError(f"unsupported artifact kind: {artifact_kind}")
    if failure is not None or contract is None:
        reason = failure.failure_reason if failure is not None else "unknown_schema_load_failure"
        raise ValueError(f"unable to load schema reference for {artifact_kind}: {reason}")
    return ArtifactSchemaReference(
        artifact_kind=contract.artifact_kind,
        contract_id=contract.contract_id,
        schema_id=contract.schema_id,
        schema_version=contract.schema_version,
        schema_path=contract.schema_path,
    )


def get_collection_contract() -> CollectionContract:
    contract, failure = _load_collection_contract()
    if failure is not None or contract is None:
        reason = failure.failure_reason if failure is not None else "unknown_collection_schema_load_failure"
        raise ValueError(f"unable to load collection contract: {reason}")
    return contract


def get_provenance_contract() -> ProvenanceContract:
    contract, failure = _load_provenance_contract()
    if failure is not None or contract is None:
        reason = failure.failure_reason if failure is not None else "unknown_provenance_schema_load_failure"
        raise ValueError(f"unable to load provenance contract: {reason}")
    return contract


def get_bundle_registry() -> BundleRegistry:
    registry, failure = _load_bundle_registry()
    if failure is not None or registry is None:
        reason = failure.failure_reason if failure is not None else "unknown_bundle_registry_load_failure"
        raise ValueError(f"unable to load bundle registry: {reason}")
    return registry


def get_collection_contract_reference() -> CollectionContractReference:
    contract = get_collection_contract()
    return CollectionContractReference(
        collection_contract_id=contract.collection_contract_id,
        collection_contract_version=contract.expected_collection_contract_version,
        collection_kind=contract.collection_kind,
        schema_id=contract.schema_id,
        schema_version=contract.schema_version,
        schema_path=contract.schema_path,
    )


def get_lineage_contract() -> LineageContract:
    contract, failure = _load_lineage_contract()
    if failure is not None or contract is None:
        reason = failure.failure_reason if failure is not None else "unknown_lineage_schema_load_failure"
        raise ValueError(f"unable to load lineage contract: {reason}")
    return contract


def get_lineage_contract_reference() -> LineageContractReference:
    contract = get_lineage_contract()
    return LineageContractReference(
        lineage_contract_id=contract.lineage_contract_id,
        lineage_contract_version=contract.expected_lineage_contract_version,
        schema_id=contract.schema_id,
        schema_version=contract.schema_version,
        schema_path=contract.schema_path,
    )


def get_bundle_contract(bundle_contract_id: str, bundle_contract_version: str | None = None) -> BundleContract:
    contract, failure = _load_bundle_contract(bundle_contract_id, bundle_contract_version)
    if failure is not None or contract is None:
        reason = failure.failure_reason if failure is not None else "unknown_bundle_contract_load_failure"
        raise ValueError(
            f"unable to load bundle contract {bundle_contract_id}:{bundle_contract_version or 'any'}: {reason}"
        )
    return contract


@lru_cache(maxsize=None)
def _load_json_contract(artifact_key: str) -> tuple[JsonContract | None, SchemaLoadFailure | None]:
    relative_path = _JSON_SCHEMA_FILES[artifact_key]
    document, failure = _read_schema_document(relative_path)
    if failure is not None:
        return None, failure
    assert document is not None
    schema_failure = _validate_draft7_schema(document, schema_relative_path=relative_path)
    if schema_failure is not None:
        return None, schema_failure
    schema_id = document.get("schema_id")
    schema_version = document.get("schema_version")
    artifact_kind = document.get("artifact_kind")
    contract_id = document.get("contract_id")
    expected_contract_version = document.get("expected_contract_version")
    if not all(isinstance(item, str) for item in (schema_id, schema_version, artifact_kind, contract_id)):
        return None, SchemaLoadFailure(
            schema_path=str(_schema_path(relative_path)),
            validation_result="schema_invalid",
            failure_reason="missing_required_schema_metadata",
        )
    if artifact_kind != artifact_key:
        return None, SchemaLoadFailure(
            schema_path=str(_schema_path(relative_path)),
            validation_result="schema_invalid",
            failure_reason=f"artifact_kind_mismatch:{artifact_kind}",
        )
    if expected_contract_version is not None and not isinstance(expected_contract_version, str):
        return None, SchemaLoadFailure(
            schema_path=str(_schema_path(relative_path)),
            validation_result="schema_invalid",
            failure_reason="expected_contract_version_must_be_string",
        )
    return (
        JsonContract(
            artifact_kind=artifact_kind,
            contract_id=contract_id,
            schema_id=schema_id,
            schema_version=schema_version,
            schema_path=str(_schema_path(relative_path)),
            schema=document,
            expected_contract_version=expected_contract_version,
        ),
        None,
    )


@lru_cache(maxsize=None)
def _load_csv_contract(artifact_key: str) -> tuple[CsvContract | None, SchemaLoadFailure | None]:
    relative_path = _CSV_SCHEMA_FILES[artifact_key]
    document, failure = _read_schema_document(relative_path)
    if failure is not None:
        return None, failure
    assert document is not None
    schema_id = document.get("schema_id")
    schema_version = document.get("schema_version")
    artifact_kind = document.get("artifact_kind")
    contract_id = document.get("contract_id")
    descriptor_format = document.get("format")
    required_columns = _string_tuple(document, "required_columns")
    integer_columns = _string_tuple(document, "integer_columns")
    float_columns = _string_tuple(document, "float_columns")
    enum_columns = _enum_mapping(document, "enum_columns")
    unique_by = _string_tuple(document, "unique_by")
    allow_extra_columns = document.get("allow_extra_columns", True)
    expected_metric = document.get("expected_metric")
    if not all(isinstance(item, str) for item in (schema_id, schema_version, artifact_kind, contract_id)):
        return None, SchemaLoadFailure(
            schema_path=str(_schema_path(relative_path)),
            validation_result="schema_invalid",
            failure_reason="missing_required_schema_metadata",
        )
    if artifact_kind != artifact_key:
        return None, SchemaLoadFailure(
            schema_path=str(_schema_path(relative_path)),
            validation_result="schema_invalid",
            failure_reason=f"artifact_kind_mismatch:{artifact_kind}",
        )
    if descriptor_format != "csv_descriptor_v1":
        return None, SchemaLoadFailure(
            schema_path=str(_schema_path(relative_path)),
            validation_result="schema_invalid",
            failure_reason="unsupported_table_schema_format",
        )
    if required_columns is None or enum_columns is None:
        return None, SchemaLoadFailure(
            schema_path=str(_schema_path(relative_path)),
            validation_result="schema_invalid",
            failure_reason="invalid_column_descriptor_type",
        )
    if integer_columns is None and document.get("integer_columns") is not None:
        return None, SchemaLoadFailure(
            schema_path=str(_schema_path(relative_path)),
            validation_result="schema_invalid",
            failure_reason="invalid_integer_columns_descriptor",
        )
    if float_columns is None and document.get("float_columns") is not None:
        return None, SchemaLoadFailure(
            schema_path=str(_schema_path(relative_path)),
            validation_result="schema_invalid",
            failure_reason="invalid_float_columns_descriptor",
        )
    if integer_columns is None:
        integer_columns = ()
    if float_columns is None:
        float_columns = ()
    if unique_by is None and document.get("unique_by") is not None:
        return None, SchemaLoadFailure(
            schema_path=str(_schema_path(relative_path)),
            validation_result="schema_invalid",
            failure_reason="invalid_unique_by_descriptor",
        )
    if expected_metric is not None and not isinstance(expected_metric, str):
        return None, SchemaLoadFailure(
            schema_path=str(_schema_path(relative_path)),
            validation_result="schema_invalid",
            failure_reason="expected_metric_must_be_string",
        )
    if not isinstance(allow_extra_columns, bool):
        return None, SchemaLoadFailure(
            schema_path=str(_schema_path(relative_path)),
            validation_result="schema_invalid",
            failure_reason="allow_extra_columns_must_be_boolean",
        )
    return (
        CsvContract(
            artifact_kind=artifact_kind,
            contract_id=contract_id,
            schema_id=schema_id,
            schema_version=schema_version,
            schema_path=str(_schema_path(relative_path)),
            required_columns=required_columns,
            integer_columns=integer_columns,
            float_columns=float_columns,
            enum_columns=enum_columns,
            unique_by=unique_by,
            expected_metric=expected_metric,
            allow_extra_columns=allow_extra_columns,
        ),
        None,
    )


@lru_cache(maxsize=None)
def _load_provenance_contract() -> tuple[ProvenanceContract | None, SchemaLoadFailure | None]:
    document, failure = _read_schema_document(_PROVENANCE_SCHEMA_FILE)
    if failure is not None:
        return None, failure
    assert document is not None
    schema_failure = _validate_draft7_schema(document, schema_relative_path=_PROVENANCE_SCHEMA_FILE)
    if schema_failure is not None:
        return None, schema_failure
    schema_id = document.get("schema_id")
    schema_version = document.get("schema_version")
    artifact_kind = document.get("artifact_kind")
    contract_id = document.get("contract_id")
    expected_contract_version = document.get("expected_provenance_contract_version")
    if not all(
        isinstance(item, str)
        for item in (schema_id, schema_version, artifact_kind, contract_id, expected_contract_version)
    ):
        return None, SchemaLoadFailure(
            schema_path=str(_schema_path(_PROVENANCE_SCHEMA_FILE)),
            validation_result="schema_invalid",
            failure_reason="missing_required_provenance_schema_metadata",
        )
    return (
        ProvenanceContract(
            artifact_kind=artifact_kind,
            contract_id=contract_id,
            schema_id=schema_id,
            schema_version=schema_version,
            schema_path=str(_schema_path(_PROVENANCE_SCHEMA_FILE)),
            schema=document,
            expected_provenance_contract_version=expected_contract_version,
        ),
        None,
    )


def _bundle_artifact_specs(document: dict[str, Any], key: str) -> tuple[BundleArtifactSpec, ...] | None:
    raw_value = document.get(key, [])
    if not isinstance(raw_value, list):
        return None
    specs: list[BundleArtifactSpec] = []
    for item in raw_value:
        if not isinstance(item, dict):
            return None
        artifact_kind = item.get("artifact_kind")
        role = item.get("role")
        required = item.get("required")
        relative_path = item.get("relative_path")
        expected_schema_id = item.get("expected_schema_id")
        expected_schema_version = item.get("expected_schema_version")
        provenance_required = item.get("provenance_required")
        if not all(
            isinstance(value, str)
            for value in (artifact_kind, role, relative_path, expected_schema_id, expected_schema_version)
        ):
            return None
        if not isinstance(required, bool) or not isinstance(provenance_required, bool):
            return None
        specs.append(
            BundleArtifactSpec(
                artifact_kind=artifact_kind,
                role=role,
                required=required,
                relative_path=relative_path,
                expected_schema_id=expected_schema_id,
                expected_schema_version=expected_schema_version,
                provenance_required=provenance_required,
            )
        )
    return tuple(specs)


@lru_cache(maxsize=None)
def _load_collection_contract() -> tuple[CollectionContract | None, SchemaLoadFailure | None]:
    document, failure = _read_schema_document(_COLLECTION_SCHEMA_FILE)
    if failure is not None:
        return None, failure
    assert document is not None
    schema_failure = _validate_draft7_schema(document, schema_relative_path=_COLLECTION_SCHEMA_FILE)
    if schema_failure is not None:
        return None, schema_failure
    schema_id = document.get("schema_id")
    schema_version = document.get("schema_version")
    collection_contract_id = document.get("collection_contract_id")
    expected_collection_contract_version = document.get("expected_collection_contract_version")
    collection_kind = document.get("properties", {}).get("collection_kind", {}).get("const")
    if not all(
        isinstance(item, str)
        for item in (
            schema_id,
            schema_version,
            collection_contract_id,
            expected_collection_contract_version,
            collection_kind,
        )
    ):
        return None, SchemaLoadFailure(
            schema_path=str(_schema_path(_COLLECTION_SCHEMA_FILE)),
            validation_result="schema_invalid",
            failure_reason="missing_required_collection_schema_metadata",
        )
    return (
        CollectionContract(
            collection_contract_id=collection_contract_id,
            expected_collection_contract_version=expected_collection_contract_version,
            collection_kind=collection_kind,
            schema_id=schema_id,
            schema_version=schema_version,
            schema_path=str(_schema_path(_COLLECTION_SCHEMA_FILE)),
            schema=document,
        ),
        None,
    )


@lru_cache(maxsize=None)
def _load_lineage_contract() -> tuple[LineageContract | None, SchemaLoadFailure | None]:
    document, failure = _read_schema_document(_LINEAGE_SCHEMA_FILE)
    if failure is not None:
        return None, failure
    assert document is not None
    schema_failure = _validate_draft7_schema(document, schema_relative_path=_LINEAGE_SCHEMA_FILE)
    if schema_failure is not None:
        return None, schema_failure
    schema_id = document.get("schema_id")
    schema_version = document.get("schema_version")
    lineage_contract_id = document.get("lineage_contract_id")
    expected_lineage_contract_version = document.get("expected_lineage_contract_version")
    if not all(
        isinstance(item, str)
        for item in (
            schema_id,
            schema_version,
            lineage_contract_id,
            expected_lineage_contract_version,
        )
    ):
        return None, SchemaLoadFailure(
            schema_path=str(_schema_path(_LINEAGE_SCHEMA_FILE)),
            validation_result="schema_invalid",
            failure_reason="missing_required_lineage_schema_metadata",
        )
    return (
        LineageContract(
            lineage_contract_id=lineage_contract_id,
            expected_lineage_contract_version=expected_lineage_contract_version,
            schema_id=schema_id,
            schema_version=schema_version,
            schema_path=str(_schema_path(_LINEAGE_SCHEMA_FILE)),
            schema=document,
        ),
        None,
    )


@lru_cache(maxsize=None)
def _load_bundle_registry() -> tuple[BundleRegistry | None, SchemaLoadFailure | None]:
    registry_schema, schema_failure = _read_schema_document(_BUNDLE_REGISTRY_SCHEMA_FILE)
    if schema_failure is not None:
        return None, schema_failure
    assert registry_schema is not None
    schema_failure = _validate_draft7_schema(
        registry_schema,
        schema_relative_path=_BUNDLE_REGISTRY_SCHEMA_FILE,
    )
    if schema_failure is not None:
        return None, schema_failure

    registry_document, registry_failure = _read_schema_document(_BUNDLE_REGISTRY_FILE)
    if registry_failure is not None:
        return None, registry_failure
    assert registry_document is not None
    validator = Draft7Validator(registry_schema)
    errors = sorted(
        validator.iter_errors(registry_document),
        key=lambda item: (list(item.absolute_path), item.message),
    )
    if errors:
        first = errors[0]
        location = ".".join(str(part) for part in first.absolute_path) or "$"
        return None, SchemaLoadFailure(
            schema_path=str(_schema_path(_BUNDLE_REGISTRY_FILE)),
            validation_result="schema_invalid",
            failure_reason=f"{location}:{first.message}",
        )
    if not isinstance(registry_document, dict):
        return None, SchemaLoadFailure(
            schema_path=str(_schema_path(_BUNDLE_REGISTRY_FILE)),
            validation_result="schema_invalid",
            failure_reason="bundle_registry_document_not_object",
        )
    schema_id = registry_document.get("schema_id")
    schema_version = registry_document.get("schema_version")
    registry_id = registry_document.get("registry_id")
    registry_version = registry_document.get("registry_version")
    raw_entries = registry_document.get("entries")
    if not all(isinstance(item, str) for item in (schema_id, schema_version, registry_id, registry_version)):
        return None, SchemaLoadFailure(
            schema_path=str(_schema_path(_BUNDLE_REGISTRY_FILE)),
            validation_result="schema_invalid",
            failure_reason="missing_required_bundle_registry_metadata",
        )
    if not isinstance(raw_entries, list):
        return None, SchemaLoadFailure(
            schema_path=str(_schema_path(_BUNDLE_REGISTRY_FILE)),
            validation_result="schema_invalid",
            failure_reason="bundle_registry_entries_not_list",
        )
    entries: list[BundleRegistryEntry] = []
    seen_contracts: set[tuple[str, str]] = set()
    seen_kinds: set[str] = set()
    for item in raw_entries:
        if not isinstance(item, dict):
            return None, SchemaLoadFailure(
                schema_path=str(_schema_path(_BUNDLE_REGISTRY_FILE)),
                validation_result="schema_invalid",
                failure_reason="bundle_registry_entry_not_object",
            )
        bundle_contract_id = item.get("bundle_contract_id")
        bundle_contract_version = item.get("bundle_contract_version")
        entry_schema_id = item.get("schema_id")
        entry_schema_version = item.get("schema_version")
        schema_relative_path = item.get("schema_relative_path")
        bundle_kind = item.get("bundle_kind")
        allowed_producer_ids = _string_tuple(item, "allowed_producer_ids")
        if not all(
            isinstance(value, str)
            for value in (
                bundle_contract_id,
                bundle_contract_version,
                entry_schema_id,
                entry_schema_version,
                schema_relative_path,
                bundle_kind,
            )
        ) or allowed_producer_ids is None:
            return None, SchemaLoadFailure(
                schema_path=str(_schema_path(_BUNDLE_REGISTRY_FILE)),
                validation_result="schema_invalid",
                failure_reason="bundle_registry_entry_invalid",
            )
        contract_key = (bundle_contract_id, bundle_contract_version)
        if contract_key in seen_contracts:
            return None, SchemaLoadFailure(
                schema_path=str(_schema_path(_BUNDLE_REGISTRY_FILE)),
                validation_result="schema_invalid",
                failure_reason=f"duplicate_bundle_contract_entry:{bundle_contract_id}:{bundle_contract_version}",
            )
        if bundle_kind in seen_kinds:
            return None, SchemaLoadFailure(
                schema_path=str(_schema_path(_BUNDLE_REGISTRY_FILE)),
                validation_result="schema_invalid",
                failure_reason=f"duplicate_bundle_kind_entry:{bundle_kind}",
            )
        seen_contracts.add(contract_key)
        seen_kinds.add(bundle_kind)
        entries.append(
            BundleRegistryEntry(
                bundle_contract_id=bundle_contract_id,
                bundle_contract_version=bundle_contract_version,
                schema_id=entry_schema_id,
                schema_version=entry_schema_version,
                schema_relative_path=schema_relative_path,
                bundle_kind=bundle_kind,
                allowed_producer_ids=allowed_producer_ids,
            )
        )
    return (
        BundleRegistry(
            registry_id=registry_id,
            registry_version=registry_version,
            schema_id=schema_id,
            schema_version=schema_version,
            schema_path=str(_schema_path(_BUNDLE_REGISTRY_FILE)),
            entries=tuple(entries),
        ),
        None,
    )


def _resolve_bundle_registry_entry(
    bundle_contract_id: str,
    bundle_contract_version: str | None = None,
) -> tuple[BundleRegistryEntry | None, SchemaLoadFailure | None]:
    registry, failure = _load_bundle_registry()
    if failure is not None:
        return None, failure
    assert registry is not None
    matches = [
        entry
        for entry in registry.entries
        if entry.bundle_contract_id == bundle_contract_id
        and (bundle_contract_version is None or entry.bundle_contract_version == bundle_contract_version)
    ]
    if not matches:
        return None, SchemaLoadFailure(
            schema_path=registry.schema_path,
            validation_result="bundle_registry_entry_missing",
            failure_reason=f"bundle_contract_not_resolved:{bundle_contract_id}:{bundle_contract_version or 'any'}",
        )
    if len(matches) != 1:
        return None, SchemaLoadFailure(
            schema_path=registry.schema_path,
            validation_result="bundle_registry_entry_ambiguous",
            failure_reason=f"bundle_contract_resolution_ambiguous:{bundle_contract_id}:{bundle_contract_version or 'any'}",
        )
    return matches[0], None


@lru_cache(maxsize=None)
def _load_bundle_contract(
    bundle_contract_id: str,
    bundle_contract_version: str | None = None,
) -> tuple[BundleContract | None, SchemaLoadFailure | None]:
    registry_entry, registry_failure = _resolve_bundle_registry_entry(
        bundle_contract_id,
        bundle_contract_version,
    )
    if registry_failure is not None:
        return None, registry_failure
    assert registry_entry is not None
    relative_path = registry_entry.schema_relative_path
    document, failure = _read_schema_document(relative_path)
    if failure is not None:
        return None, failure
    assert document is not None
    schema_id = document.get("schema_id")
    schema_version = document.get("schema_version")
    bundle_kind = document.get("bundle_kind")
    read_contract_id = document.get("bundle_contract_id")
    bundle_contract_version = document.get("bundle_contract_version")
    descriptor_format = document.get("format")
    provenance_sidecar_filename = document.get("provenance_sidecar_filename")
    consumer_scope = document.get("consumer_scope")
    allowed_producer_ids = _string_tuple(document, "allowed_producer_ids")
    required_output_artifacts = _bundle_artifact_specs(document, "required_output_artifacts")
    optional_output_artifacts = _bundle_artifact_specs(document, "optional_output_artifacts")
    allow_extra_unconsumed_outputs = document.get("allow_extra_unconsumed_outputs")
    if not all(
        isinstance(value, str)
        for value in (
            schema_id,
            schema_version,
            bundle_kind,
            read_contract_id,
            bundle_contract_version,
            provenance_sidecar_filename,
            consumer_scope,
        )
    ):
        return None, SchemaLoadFailure(
            schema_path=str(_schema_path(relative_path)),
            validation_result="schema_invalid",
            failure_reason="missing_required_bundle_schema_metadata",
        )
    if read_contract_id != registry_entry.bundle_contract_id:
        return None, SchemaLoadFailure(
            schema_path=str(_schema_path(relative_path)),
            validation_result="schema_invalid",
            failure_reason=f"bundle_contract_id_mismatch:{read_contract_id}",
        )
    if bundle_contract_version != registry_entry.bundle_contract_version and bundle_contract_version is not None:
        return None, SchemaLoadFailure(
            schema_path=str(_schema_path(relative_path)),
            validation_result="schema_invalid",
            failure_reason=f"bundle_contract_version_mismatch:{bundle_contract_version}",
        )
    if descriptor_format != "bundle_descriptor_v1":
        return None, SchemaLoadFailure(
            schema_path=str(_schema_path(relative_path)),
            validation_result="schema_invalid",
            failure_reason="unsupported_bundle_schema_format",
        )
    if allowed_producer_ids is None or required_output_artifacts is None or optional_output_artifacts is None:
        return None, SchemaLoadFailure(
            schema_path=str(_schema_path(relative_path)),
            validation_result="schema_invalid",
            failure_reason="invalid_bundle_descriptor_type",
        )
    if not isinstance(allow_extra_unconsumed_outputs, bool):
        return None, SchemaLoadFailure(
            schema_path=str(_schema_path(relative_path)),
            validation_result="schema_invalid",
            failure_reason="allow_extra_unconsumed_outputs_must_be_boolean",
        )
    if schema_id != registry_entry.schema_id or schema_version != registry_entry.schema_version:
        return None, SchemaLoadFailure(
            schema_path=str(_schema_path(relative_path)),
            validation_result="schema_invalid",
            failure_reason="bundle_schema_reference_mismatch_with_registry",
        )
    if bundle_kind != registry_entry.bundle_kind:
        return None, SchemaLoadFailure(
            schema_path=str(_schema_path(relative_path)),
            validation_result="schema_invalid",
            failure_reason="bundle_kind_mismatch_with_registry",
        )
    if bundle_contract_version != registry_entry.bundle_contract_version:
        return None, SchemaLoadFailure(
            schema_path=str(_schema_path(relative_path)),
            validation_result="schema_invalid",
            failure_reason="bundle_contract_version_mismatch_with_registry",
        )
    if tuple(allowed_producer_ids) != registry_entry.allowed_producer_ids:
        return None, SchemaLoadFailure(
            schema_path=str(_schema_path(relative_path)),
            validation_result="schema_invalid",
            failure_reason="allowed_producer_ids_mismatch_with_registry",
        )
    return (
        BundleContract(
            bundle_kind=bundle_kind,
            bundle_contract_id=read_contract_id,
            bundle_contract_version=bundle_contract_version,
            schema_id=schema_id,
            schema_version=schema_version,
            schema_path=str(_schema_path(relative_path)),
            provenance_sidecar_filename=provenance_sidecar_filename,
            consumer_scope=consumer_scope,
            allowed_producer_ids=allowed_producer_ids,
            required_output_artifacts=required_output_artifacts,
            optional_output_artifacts=optional_output_artifacts,
            allow_extra_unconsumed_outputs=allow_extra_unconsumed_outputs,
        ),
        None,
    )


@lru_cache(maxsize=None)
def _bundle_registry_entries_by_kind() -> dict[str, BundleRegistryEntry]:
    mapping: dict[str, BundleRegistryEntry] = {}
    registry, failure = _load_bundle_registry()
    if failure is not None or registry is None:
        return mapping
    for entry in registry.entries:
        mapping[entry.bundle_kind] = entry
    return mapping


@lru_cache(maxsize=None)
def _known_consumed_relative_paths() -> dict[str, str]:
    paths: dict[str, str] = {}
    registry, failure = _load_bundle_registry()
    if failure is not None or registry is None:
        return paths
    for entry in registry.entries:
        contract, failure = _load_bundle_contract(entry.bundle_contract_id, entry.bundle_contract_version)
        if failure is not None or contract is None:
            continue
        for spec in contract.required_output_artifacts + contract.optional_output_artifacts:
            paths[spec.relative_path] = spec.artifact_kind
    return paths


def get_bundle_contract_reference_by_kind(bundle_kind: str) -> BundleContractReference:
    entry = _bundle_registry_entries_by_kind().get(bundle_kind)
    if entry is None:
        raise KeyError(f"unsupported bundle kind: {bundle_kind}")
    contract, failure = _load_bundle_contract(entry.bundle_contract_id, entry.bundle_contract_version)
    if failure is not None or contract is None:
        reason = failure.failure_reason if failure is not None else "unknown_bundle_schema_load_failure"
        raise ValueError(f"unable to load bundle schema reference for {bundle_kind}: {reason}")
    return BundleContractReference(
        bundle_kind=contract.bundle_kind,
        bundle_contract_id=contract.bundle_contract_id,
        bundle_contract_version=contract.bundle_contract_version,
        schema_id=contract.schema_id,
        schema_version=contract.schema_version,
        schema_path=contract.schema_path,
    )


def _missing_artifact(
    contract_id: str,
    artifact_kind: str,
    artifact_path: str,
    expected_version: str | None,
    *,
    schema_id: str | None,
    schema_version: str | None,
    schema_path: str | None,
) -> ArtifactContractResult:
    return ArtifactContractResult(
        artifact_kind=artifact_kind,
        contract_id=contract_id,
        schema_id=schema_id,
        schema_version=schema_version,
        schema_path=schema_path,
        path=artifact_path,
        validation_state="missing_artifact",
        expected_contract_version=expected_version,
        read_contract_version=None,
        validation_result="file_missing",
        failure_reason="file_not_found",
    )


def _insufficient(
    *,
    contract_id: str,
    artifact_kind: str,
    artifact_path: str,
    expected_version: str | None,
    read_version: str | None,
    validation_result: str,
    failure_reason: str,
    schema_id: str | None,
    schema_version: str | None,
    schema_path: str | None,
    payload: dict[str, Any] | None = None,
    rows: tuple[dict[str, str], ...] = (),
) -> ArtifactContractResult:
    return ArtifactContractResult(
        artifact_kind=artifact_kind,
        contract_id=contract_id,
        schema_id=schema_id,
        schema_version=schema_version,
        schema_path=schema_path,
        path=artifact_path,
        validation_state="insufficient_evidence",
        expected_contract_version=expected_version,
        read_contract_version=read_version,
        validation_result=validation_result,
        failure_reason=failure_reason,
        payload=payload,
        rows=rows,
    )


def _not_run(
    *,
    contract_id: str,
    artifact_kind: str,
    artifact_path: str,
    expected_version: str | None,
    schema_id: str | None,
    schema_version: str | None,
    schema_path: str | None,
    read_version: str | None = None,
    payload: dict[str, Any] | None = None,
) -> ArtifactContractResult:
    return ArtifactContractResult(
        artifact_kind=artifact_kind,
        contract_id=contract_id,
        schema_id=schema_id,
        schema_version=schema_version,
        schema_path=schema_path,
        path=artifact_path,
        validation_state="not_run",
        expected_contract_version=expected_version,
        read_contract_version=read_version,
        validation_result="artifact_present_but_not_run",
        failure_reason="no_rows",
        payload=payload,
    )


def _valid(
    *,
    contract_id: str,
    artifact_kind: str,
    artifact_path: str,
    expected_version: str | None,
    schema_id: str,
    schema_version: str,
    schema_path: str,
    read_version: str | None,
    payload: dict[str, Any] | None = None,
    rows: tuple[dict[str, str], ...] = (),
) -> ArtifactContractResult:
    return ArtifactContractResult(
        artifact_kind=artifact_kind,
        contract_id=contract_id,
        schema_id=schema_id,
        schema_version=schema_version,
        schema_path=schema_path,
        path=artifact_path,
        validation_state="valid",
        expected_contract_version=expected_version,
        read_contract_version=read_version,
        validation_result="contract_valid",
        failure_reason=None,
        payload=payload,
        rows=rows,
    )


def _with_provenance(
    result: ArtifactContractResult,
    *,
    provenance_schema_id: str,
    provenance_schema_version: str,
    provenance_schema_path: str,
    producer_id: str,
    producer_version: str,
    run_id: str,
    generated_at_utc: str,
    completed_at_utc: str,
    source_revision_state: str,
    output_sha256: str,
) -> ArtifactContractResult:
    return ArtifactContractResult(
        artifact_kind=result.artifact_kind,
        contract_id=result.contract_id,
        schema_id=result.schema_id,
        schema_version=result.schema_version,
        schema_path=result.schema_path,
        path=result.path,
        validation_state=result.validation_state,
        expected_contract_version=result.expected_contract_version,
        read_contract_version=result.read_contract_version,
        validation_result=result.validation_result,
        failure_reason=result.failure_reason,
        provenance_schema_id=provenance_schema_id,
        provenance_schema_version=provenance_schema_version,
        provenance_schema_path=provenance_schema_path,
        producer_id=producer_id,
        producer_version=producer_version,
        run_id=run_id,
        generated_at_utc=generated_at_utc,
        completed_at_utc=completed_at_utc,
        source_revision_state=source_revision_state,
        output_sha256=output_sha256,
        payload=result.payload,
        rows=result.rows,
    )


def _with_bundle_context(
    result: ArtifactContractResult,
    bundle_result: BundleContractResult,
) -> ArtifactContractResult:
    return ArtifactContractResult(
        artifact_kind=result.artifact_kind,
        contract_id=result.contract_id,
        schema_id=result.schema_id,
        schema_version=result.schema_version,
        schema_path=result.schema_path,
        path=result.path,
        validation_state=result.validation_state,
        expected_contract_version=result.expected_contract_version,
        read_contract_version=result.read_contract_version,
        validation_result=result.validation_result,
        failure_reason=result.failure_reason,
        provenance_schema_id=result.provenance_schema_id,
        provenance_schema_version=result.provenance_schema_version,
        provenance_schema_path=result.provenance_schema_path,
        producer_id=result.producer_id,
        producer_version=result.producer_version,
        run_id=result.run_id,
        generated_at_utc=result.generated_at_utc,
        completed_at_utc=result.completed_at_utc,
        source_revision_state=result.source_revision_state,
        output_sha256=result.output_sha256,
        bundle_kind=bundle_result.bundle_kind,
        bundle_contract_id=bundle_result.bundle_contract_id,
        bundle_contract_version=bundle_result.bundle_contract_version,
        bundle_schema_id=bundle_result.bundle_schema_id,
        bundle_schema_version=bundle_result.bundle_schema_version,
        bundle_schema_path=bundle_result.bundle_schema_path,
        bundle_validation_state=bundle_result.validation_state,
        producer_compatibility_state=bundle_result.producer_compatibility_state,
        payload=result.payload,
        rows=result.rows,
    )


def _with_collection_context(
    result: ArtifactContractResult,
    *,
    collection_result: CollectionContractResult,
    bundle_slot: str,
) -> ArtifactContractResult:
    validation_state = result.validation_state
    validation_result = result.validation_result
    failure_reason = result.failure_reason
    if not collection_result.valid and result.validation_state != "missing_artifact":
        validation_state = "insufficient_evidence"
        validation_result = "collection_validation_failed"
        failure_reason = collection_result.failure_reason or collection_result.validation_result
    return ArtifactContractResult(
        artifact_kind=result.artifact_kind,
        contract_id=result.contract_id,
        schema_id=result.schema_id,
        schema_version=result.schema_version,
        schema_path=result.schema_path,
        path=result.path,
        validation_state=validation_state,
        expected_contract_version=result.expected_contract_version,
        read_contract_version=result.read_contract_version,
        validation_result=validation_result,
        failure_reason=failure_reason,
        provenance_schema_id=result.provenance_schema_id,
        provenance_schema_version=result.provenance_schema_version,
        provenance_schema_path=result.provenance_schema_path,
        producer_id=result.producer_id,
        producer_version=result.producer_version,
        run_id=result.run_id,
        generated_at_utc=result.generated_at_utc,
        completed_at_utc=result.completed_at_utc,
        source_revision_state=result.source_revision_state,
        output_sha256=result.output_sha256,
        bundle_kind=result.bundle_kind,
        bundle_contract_id=result.bundle_contract_id,
        bundle_contract_version=result.bundle_contract_version,
        bundle_schema_id=result.bundle_schema_id,
        bundle_schema_version=result.bundle_schema_version,
        bundle_schema_path=result.bundle_schema_path,
        bundle_validation_state=result.bundle_validation_state,
        producer_compatibility_state=result.producer_compatibility_state,
        collection_contract_id=collection_result.collection_contract_id,
        collection_contract_version=collection_result.collection_contract_version,
        collection_kind=collection_result.collection_kind,
        collection_layout_mode=collection_result.layout_mode,
        collection_validation_state=collection_result.validation_state,
        bundle_slot=bundle_slot,
        payload=result.payload,
        rows=result.rows,
    )


def _with_lineage_context(
    result: ArtifactContractResult,
    *,
    lineage_result: CollectionLineageResult,
) -> ArtifactContractResult:
    validation_state = result.validation_state
    validation_result = result.validation_result
    failure_reason = result.failure_reason
    if (
        not lineage_result.valid
        and result.validation_state != "missing_artifact"
        and result.validation_result != "collection_validation_failed"
    ):
        validation_state = "insufficient_evidence"
        validation_result = "lineage_validation_failed"
        failure_reason = lineage_result.failure_reason or lineage_result.validation_result
    return ArtifactContractResult(
        artifact_kind=result.artifact_kind,
        contract_id=result.contract_id,
        schema_id=result.schema_id,
        schema_version=result.schema_version,
        schema_path=result.schema_path,
        path=result.path,
        validation_state=validation_state,
        expected_contract_version=result.expected_contract_version,
        read_contract_version=result.read_contract_version,
        validation_result=validation_result,
        failure_reason=failure_reason,
        provenance_schema_id=result.provenance_schema_id,
        provenance_schema_version=result.provenance_schema_version,
        provenance_schema_path=result.provenance_schema_path,
        producer_id=result.producer_id,
        producer_version=result.producer_version,
        run_id=result.run_id,
        generated_at_utc=result.generated_at_utc,
        completed_at_utc=result.completed_at_utc,
        source_revision_state=result.source_revision_state,
        output_sha256=result.output_sha256,
        bundle_kind=result.bundle_kind,
        bundle_contract_id=result.bundle_contract_id,
        bundle_contract_version=result.bundle_contract_version,
        bundle_schema_id=result.bundle_schema_id,
        bundle_schema_version=result.bundle_schema_version,
        bundle_schema_path=result.bundle_schema_path,
        bundle_validation_state=result.bundle_validation_state,
        producer_compatibility_state=result.producer_compatibility_state,
        collection_contract_id=result.collection_contract_id,
        collection_contract_version=result.collection_contract_version,
        collection_kind=result.collection_kind,
        collection_layout_mode=result.collection_layout_mode,
        collection_validation_state=result.collection_validation_state,
        lineage_contract_id=lineage_result.lineage_contract_id,
        lineage_contract_version=lineage_result.lineage_contract_version,
        run_family_id=lineage_result.run_family_id,
        lineage_validation_state=lineage_result.validation_state,
        bundle_slot=result.bundle_slot,
        payload=result.payload,
        rows=result.rows,
    )


def _relative_to_bundle_root(bundle_root: Path, artifact_path: Path) -> str:
    try:
        return artifact_path.relative_to(bundle_root).as_posix()
    except ValueError:
        return os.path.relpath(artifact_path, bundle_root).replace(os.sep, "/")


def _load_validated_provenance_payload(
    bundle_root: Path,
) -> tuple[dict[str, Any] | None, ProvenanceContract | None, str | None, str | None]:
    provenance_contract, schema_failure = _load_provenance_contract()
    if schema_failure is not None:
        return None, None, schema_failure.validation_result, schema_failure.failure_reason
    assert provenance_contract is not None
    provenance_path = bundle_root / ARTIFACT_BUNDLE_PROVENANCE_FILENAME
    if not provenance_path.exists():
        return None, provenance_contract, "provenance_missing", "provenance_file_not_found"
    try:
        provenance_payload = json.loads(provenance_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return None, provenance_contract, "provenance_invalid_json", f"json_decode_error:{exc.msg}"
    validator = Draft7Validator(provenance_contract.schema)
    errors = sorted(validator.iter_errors(provenance_payload), key=lambda item: (list(item.absolute_path), item.message))
    if errors:
        first = errors[0]
        location = ".".join(str(part) for part in first.absolute_path) or "$"
        return None, provenance_contract, "provenance_schema_invalid", f"{location}:{first.message}"
    if not isinstance(provenance_payload, dict):
        return None, provenance_contract, "provenance_schema_invalid", "provenance_payload_not_object"
    if provenance_payload.get("provenance_contract_version") != provenance_contract.expected_provenance_contract_version:
        return None, provenance_contract, "provenance_contract_version_invalid", "unexpected_provenance_contract_version"
    return provenance_payload, provenance_contract, None, None


def _bundle_invalid(
    *,
    bundle_root: Path,
    provenance_contract: ProvenanceContract | None,
    provenance_payload: dict[str, Any] | None,
    validation_result: str,
    failure_reason: str,
    bundle_contract: BundleContract | None = None,
    required_artifacts_status: dict[str, str] | None = None,
    producer_compatibility_state: str | None = None,
) -> BundleContractResult:
    source_context = provenance_payload.get("source_context", {}) if isinstance(provenance_payload, dict) else {}
    return BundleContractResult(
        bundle_root=str(bundle_root),
        bundle_kind=(bundle_contract.bundle_kind if bundle_contract is not None else provenance_payload.get("bundle_kind") if isinstance(provenance_payload, dict) else None),
        bundle_contract_id=(bundle_contract.bundle_contract_id if bundle_contract is not None else provenance_payload.get("bundle_contract_id") if isinstance(provenance_payload, dict) else None),
        bundle_contract_version=(bundle_contract.bundle_contract_version if bundle_contract is not None else provenance_payload.get("bundle_contract_version") if isinstance(provenance_payload, dict) else None),
        bundle_schema_id=bundle_contract.schema_id if bundle_contract is not None else None,
        bundle_schema_version=bundle_contract.schema_version if bundle_contract is not None else None,
        bundle_schema_path=bundle_contract.schema_path if bundle_contract is not None else None,
        producer_id=str(provenance_payload.get("producer_id")) if isinstance(provenance_payload, dict) and provenance_payload.get("producer_id") is not None else None,
        producer_version=str(provenance_payload.get("producer_version")) if isinstance(provenance_payload, dict) and provenance_payload.get("producer_version") is not None else None,
        run_id=str(provenance_payload.get("run_id")) if isinstance(provenance_payload, dict) and provenance_payload.get("run_id") is not None else None,
        source_revision_state=str(source_context.get("source_revision_state")) if source_context.get("source_revision_state") is not None else None,
        validation_state="insufficient_evidence",
        validation_result=validation_result,
        failure_reason=failure_reason,
        required_artifacts_status=dict(sorted((required_artifacts_status or {}).items())),
        producer_compatibility_state=producer_compatibility_state,
    )


def _bundle_valid(
    *,
    bundle_root: Path,
    provenance_payload: dict[str, Any],
    provenance_contract: ProvenanceContract,
    bundle_contract: BundleContract,
    required_artifacts_status: dict[str, str],
    producer_compatibility_state: str,
) -> BundleContractResult:
    source_context = provenance_payload.get("source_context", {})
    return BundleContractResult(
        bundle_root=str(bundle_root),
        bundle_kind=bundle_contract.bundle_kind,
        bundle_contract_id=bundle_contract.bundle_contract_id,
        bundle_contract_version=bundle_contract.bundle_contract_version,
        bundle_schema_id=bundle_contract.schema_id,
        bundle_schema_version=bundle_contract.schema_version,
        bundle_schema_path=bundle_contract.schema_path,
        producer_id=str(provenance_payload.get("producer_id")),
        producer_version=str(provenance_payload.get("producer_version")),
        run_id=str(provenance_payload.get("run_id")),
        source_revision_state=str(source_context.get("source_revision_state")),
        validation_state="valid",
        validation_result="bundle_contract_valid",
        failure_reason=None,
        required_artifacts_status=dict(sorted(required_artifacts_status.items())),
        producer_compatibility_state=producer_compatibility_state,
    )


def _collection_invalid(
    *,
    collection_root: Path,
    layout_mode: str,
    validation_result: str,
    failure_reason: str,
    collection_contract: CollectionContract | None = None,
    payload: dict[str, Any] | None = None,
    bundle_slots_status: dict[str, str] | None = None,
) -> CollectionContractResult:
    return CollectionContractResult(
        collection_root=str(collection_root),
        collection_contract_id=(
            collection_contract.collection_contract_id
            if collection_contract is not None
            else str(payload.get("collection_contract_id")) if isinstance(payload, dict) and payload.get("collection_contract_id") is not None else None
        ),
        collection_contract_version=(
            str(payload.get("collection_contract_version"))
            if isinstance(payload, dict) and payload.get("collection_contract_version") is not None
            else None
        ),
        collection_kind=(
            collection_contract.collection_kind
            if collection_contract is not None
            else str(payload.get("collection_kind")) if isinstance(payload, dict) and payload.get("collection_kind") is not None else None
        ),
        layout_mode=layout_mode,
        assembler_id=str(payload.get("assembler_id")) if isinstance(payload, dict) and payload.get("assembler_id") is not None else None,
        assembler_version=str(payload.get("assembler_version")) if isinstance(payload, dict) and payload.get("assembler_version") is not None else None,
        validation_state="insufficient_evidence",
        validation_result=validation_result,
        failure_reason=failure_reason,
        bundle_slots_status=dict(sorted((bundle_slots_status or {}).items())),
    )


def _collection_valid(
    *,
    collection_root: Path,
    layout_mode: str,
    collection_contract: CollectionContract | None,
    payload: dict[str, Any] | None,
    bundle_slots_status: dict[str, str],
    validation_result: str,
) -> CollectionContractResult:
    return CollectionContractResult(
        collection_root=str(collection_root),
        collection_contract_id=(
            collection_contract.collection_contract_id
            if collection_contract is not None
            else None
        ),
        collection_contract_version=(
            str(payload.get("collection_contract_version"))
            if isinstance(payload, dict) and payload.get("collection_contract_version") is not None
            else None
        ),
        collection_kind=(
            collection_contract.collection_kind
            if collection_contract is not None
            else None
        ),
        layout_mode=layout_mode,
        assembler_id=str(payload.get("assembler_id")) if isinstance(payload, dict) and payload.get("assembler_id") is not None else None,
        assembler_version=str(payload.get("assembler_version")) if isinstance(payload, dict) and payload.get("assembler_version") is not None else None,
        validation_state="valid",
        validation_result=validation_result,
        failure_reason=None,
        bundle_slots_status=dict(sorted(bundle_slots_status.items())),
    )


def _looks_like_aggregated_layout(collection_root: Path, bundle_roots: dict[str, Path]) -> bool:
    if (collection_root / PAPER2_ACCEPTANCE_INPUT_MANIFEST_FILENAME).exists():
        return True
    if any((collection_root / slot).exists() for slot in _COLLECTION_BUNDLE_SLOTS):
        return True
    return any(root != collection_root for root in bundle_roots.values())


def validate_collection_root(
    collection_root: str | Path,
    *,
    bundle_roots: dict[str, Path],
) -> CollectionContractResult:
    root = Path(collection_root)
    aggregated_layout = _looks_like_aggregated_layout(root, bundle_roots)
    manifest_path = root / PAPER2_ACCEPTANCE_INPUT_MANIFEST_FILENAME
    if not manifest_path.exists():
        if aggregated_layout:
            return _collection_invalid(
                collection_root=root,
                layout_mode="aggregated_bundle_collection",
                validation_result="collection_manifest_missing",
                failure_reason="aggregated_layout_requires_root_manifest",
                bundle_slots_status={
                    slot: ("present" if bundle_roots[slot].exists() else "missing_artifact")
                    for slot in _COLLECTION_BUNDLE_SLOTS
                },
            )
        return _collection_valid(
            collection_root=root,
            layout_mode="legacy_flat_fallback",
            collection_contract=None,
            payload=None,
            bundle_slots_status={slot: "legacy_flat_fallback" for slot in _COLLECTION_BUNDLE_SLOTS},
            validation_result="legacy_flat_fallback",
        )

    collection_contract, schema_failure = _load_collection_contract()
    if schema_failure is not None or collection_contract is None:
        return _collection_invalid(
            collection_root=root,
            layout_mode="aggregated_bundle_collection",
            validation_result=(schema_failure.validation_result if schema_failure is not None else "schema_invalid"),
            failure_reason=(schema_failure.failure_reason if schema_failure is not None else "collection_schema_load_failed"),
        )
    try:
        payload = json.loads(manifest_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return _collection_invalid(
            collection_root=root,
            layout_mode="aggregated_bundle_collection",
            validation_result="collection_manifest_invalid_json",
            failure_reason=f"json_decode_error:{exc.msg}",
            collection_contract=collection_contract,
        )
    validator = Draft7Validator(collection_contract.schema)
    errors = sorted(
        validator.iter_errors(payload),
        key=lambda item: (list(item.absolute_path), item.message),
    )
    if errors:
        first = errors[0]
        location = ".".join(str(part) for part in first.absolute_path) or "$"
        return _collection_invalid(
            collection_root=root,
            layout_mode="aggregated_bundle_collection",
            validation_result="collection_schema_invalid",
            failure_reason=f"{location}:{first.message}",
            collection_contract=collection_contract,
            payload=payload if isinstance(payload, dict) else None,
        )
    if not isinstance(payload, dict):
        return _collection_invalid(
            collection_root=root,
            layout_mode="aggregated_bundle_collection",
            validation_result="collection_schema_invalid",
            failure_reason="collection_manifest_not_object",
            collection_contract=collection_contract,
        )
    if payload.get("collection_contract_version") != collection_contract.expected_collection_contract_version:
        return _collection_invalid(
            collection_root=root,
            layout_mode="aggregated_bundle_collection",
            validation_result="collection_contract_version_invalid",
            failure_reason="unexpected_collection_contract_version",
            collection_contract=collection_contract,
            payload=payload,
        )
    if payload.get("collection_kind") != collection_contract.collection_kind:
        return _collection_invalid(
            collection_root=root,
            layout_mode="aggregated_bundle_collection",
            validation_result="collection_kind_invalid",
            failure_reason="unexpected_collection_kind",
            collection_contract=collection_contract,
            payload=payload,
        )

    raw_bundles = payload.get("bundles")
    if not isinstance(raw_bundles, list):
        return _collection_invalid(
            collection_root=root,
            layout_mode="aggregated_bundle_collection",
            validation_result="collection_bundles_invalid",
            failure_reason="bundles_not_list",
            collection_contract=collection_contract,
            payload=payload,
        )
    bundles_by_slot: dict[str, dict[str, Any]] = {}
    bundle_slots_status: dict[str, str] = {}
    for item in raw_bundles:
        if not isinstance(item, dict):
            return _collection_invalid(
                collection_root=root,
                layout_mode="aggregated_bundle_collection",
                validation_result="collection_bundles_invalid",
                failure_reason="bundle_entry_not_object",
                collection_contract=collection_contract,
                payload=payload,
                bundle_slots_status=bundle_slots_status,
            )
        slot = item.get("bundle_slot")
        if not isinstance(slot, str):
            return _collection_invalid(
                collection_root=root,
                layout_mode="aggregated_bundle_collection",
                validation_result="collection_bundles_invalid",
                failure_reason="bundle_slot_missing",
                collection_contract=collection_contract,
                payload=payload,
                bundle_slots_status=bundle_slots_status,
            )
        if slot in bundles_by_slot:
            bundle_slots_status[slot] = "insufficient_evidence"
            return _collection_invalid(
                collection_root=root,
                layout_mode="aggregated_bundle_collection",
                validation_result="duplicate_bundle_slot",
                failure_reason=f"duplicate_bundle_slot:{slot}",
                collection_contract=collection_contract,
                payload=payload,
                bundle_slots_status=bundle_slots_status,
            )
        bundles_by_slot[slot] = item

    for slot in _COLLECTION_BUNDLE_SLOTS:
        bundle_entry = bundles_by_slot.get(slot)
        if bundle_entry is None:
            bundle_slots_status[slot] = "missing_artifact"
            return _collection_invalid(
                collection_root=root,
                layout_mode="aggregated_bundle_collection",
                validation_result="required_bundle_slot_missing",
                failure_reason=f"required_bundle_slot_missing:{slot}",
                collection_contract=collection_contract,
                payload=payload,
                bundle_slots_status=bundle_slots_status,
            )
        relative_path = bundle_entry.get("relative_path")
        if not isinstance(relative_path, str) or Path(relative_path).is_absolute():
            bundle_slots_status[slot] = "insufficient_evidence"
            return _collection_invalid(
                collection_root=root,
                layout_mode="aggregated_bundle_collection",
                validation_result="bundle_relative_path_invalid",
                failure_reason=f"bundle_relative_path_invalid:{slot}",
                collection_contract=collection_contract,
                payload=payload,
                bundle_slots_status=bundle_slots_status,
            )
        bundle_root = root / relative_path
        expected_root = bundle_roots[slot]
        if bundle_root != expected_root:
            bundle_slots_status[slot] = "insufficient_evidence"
            return _collection_invalid(
                collection_root=root,
                layout_mode="aggregated_bundle_collection",
                validation_result="bundle_relative_path_mismatch",
                failure_reason=f"bundle_relative_path_mismatch:{slot}:{relative_path}",
                collection_contract=collection_contract,
                payload=payload,
                bundle_slots_status=bundle_slots_status,
            )
        if not bundle_root.exists():
            bundle_slots_status[slot] = "missing_artifact"
            return _collection_invalid(
                collection_root=root,
                layout_mode="aggregated_bundle_collection",
                validation_result="required_bundle_missing",
                failure_reason=f"required_bundle_missing:{slot}",
                collection_contract=collection_contract,
                payload=payload,
                bundle_slots_status=bundle_slots_status,
            )

        registry_entry, registry_failure = _resolve_bundle_registry_entry(
            str(bundle_entry.get("bundle_contract_id")),
            str(bundle_entry.get("bundle_contract_version")),
        )
        if registry_failure is not None or registry_entry is None:
            bundle_slots_status[slot] = "insufficient_evidence"
            return _collection_invalid(
                collection_root=root,
                layout_mode="aggregated_bundle_collection",
                validation_result=(registry_failure.validation_result if registry_failure is not None else "bundle_registry_entry_missing"),
                failure_reason=(registry_failure.failure_reason if registry_failure is not None else f"bundle_contract_not_resolved:{slot}"),
                collection_contract=collection_contract,
                payload=payload,
                bundle_slots_status=bundle_slots_status,
            )
        if bundle_entry.get("bundle_kind") != registry_entry.bundle_kind:
            bundle_slots_status[slot] = "insufficient_evidence"
            return _collection_invalid(
                collection_root=root,
                layout_mode="aggregated_bundle_collection",
                validation_result="bundle_kind_mismatch",
                failure_reason=f"bundle_kind_mismatch:{slot}",
                collection_contract=collection_contract,
                payload=payload,
                bundle_slots_status=bundle_slots_status,
            )
        if bundle_entry.get("producer_id") not in registry_entry.allowed_producer_ids:
            bundle_slots_status[slot] = "insufficient_evidence"
            return _collection_invalid(
                collection_root=root,
                layout_mode="aggregated_bundle_collection",
                validation_result="producer_id_not_allowed",
                failure_reason=f"producer_id_not_allowed:{slot}:{bundle_entry.get('producer_id')}",
                collection_contract=collection_contract,
                payload=payload,
                bundle_slots_status=bundle_slots_status,
            )
        provenance_payload, _, provenance_validation, provenance_failure = _load_validated_provenance_payload(bundle_root)
        if provenance_validation is not None or provenance_payload is None:
            bundle_slots_status[slot] = "insufficient_evidence"
            return _collection_invalid(
                collection_root=root,
                layout_mode="aggregated_bundle_collection",
                validation_result="collection_bundle_provenance_invalid",
                failure_reason=provenance_failure or provenance_validation or f"bundle_provenance_missing:{slot}",
                collection_contract=collection_contract,
                payload=payload,
                bundle_slots_status=bundle_slots_status,
            )
        source_context = provenance_payload.get("source_context") or {}
        comparisons = (
            ("bundle_contract_id", provenance_payload.get("bundle_contract_id")),
            ("bundle_contract_version", provenance_payload.get("bundle_contract_version")),
            ("bundle_kind", provenance_payload.get("bundle_kind")),
            ("producer_id", provenance_payload.get("producer_id")),
            ("producer_version", provenance_payload.get("producer_version")),
            ("run_id", provenance_payload.get("run_id")),
        )
        for field_name, actual_value in comparisons:
            expected_value = bundle_entry.get(field_name)
            if expected_value != actual_value:
                bundle_slots_status[slot] = "insufficient_evidence"
                return _collection_invalid(
                    collection_root=root,
                    layout_mode="aggregated_bundle_collection",
                    validation_result="collection_bundle_metadata_mismatch",
                    failure_reason=f"{slot}:{field_name}_mismatch",
                    collection_contract=collection_contract,
                    payload=payload,
                    bundle_slots_status=bundle_slots_status,
                )
        if bundle_entry.get("source_revision_state") != source_context.get("source_revision_state"):
            bundle_slots_status[slot] = "insufficient_evidence"
            return _collection_invalid(
                collection_root=root,
                layout_mode="aggregated_bundle_collection",
                validation_result="collection_bundle_metadata_mismatch",
                failure_reason=f"{slot}:source_revision_state_mismatch",
                collection_contract=collection_contract,
                payload=payload,
                bundle_slots_status=bundle_slots_status,
            )
        parameter_fingerprint = bundle_entry.get("parameter_fingerprint_sha256")
        if parameter_fingerprint is not None and parameter_fingerprint != provenance_payload.get("parameter_fingerprint_sha256"):
            bundle_slots_status[slot] = "insufficient_evidence"
            return _collection_invalid(
                collection_root=root,
                layout_mode="aggregated_bundle_collection",
                validation_result="collection_bundle_metadata_mismatch",
                failure_reason=f"{slot}:parameter_fingerprint_sha256_mismatch",
                collection_contract=collection_contract,
                payload=payload,
                bundle_slots_status=bundle_slots_status,
            )
        if bundle_entry.get("provenance_sidecar_filename") != ARTIFACT_BUNDLE_PROVENANCE_FILENAME:
            bundle_slots_status[slot] = "insufficient_evidence"
            return _collection_invalid(
                collection_root=root,
                layout_mode="aggregated_bundle_collection",
                validation_result="collection_bundle_metadata_mismatch",
                failure_reason=f"{slot}:provenance_sidecar_filename_mismatch",
                collection_contract=collection_contract,
                payload=payload,
                bundle_slots_status=bundle_slots_status,
            )
        bundle_slots_status[slot] = "present"

    return _collection_valid(
        collection_root=root,
        layout_mode="aggregated_bundle_collection",
        collection_contract=collection_contract,
        payload=payload,
        bundle_slots_status=bundle_slots_status,
        validation_result="collection_contract_valid",
    )


def _lineage_invalid(
    *,
    collection_root: Path,
    lineage_contract: LineageContract | None = None,
    payload: dict[str, Any] | None = None,
    validation_result: str,
    failure_reason: str,
    coherence_assertions: dict[str, str] | None = None,
) -> CollectionLineageResult:
    return CollectionLineageResult(
        collection_root=str(collection_root),
        lineage_contract_id=(
            lineage_contract.lineage_contract_id
            if lineage_contract is not None
            else str(payload.get("lineage_contract_id")) if isinstance(payload, dict) and payload.get("lineage_contract_id") is not None else None
        ),
        lineage_contract_version=(
            str(payload.get("lineage_contract_version"))
            if isinstance(payload, dict) and payload.get("lineage_contract_version") is not None
            else None
        ),
        run_family_id=(
            str(payload.get("run_family_id"))
            if isinstance(payload, dict) and payload.get("run_family_id") is not None
            else None
        ),
        validation_state="insufficient_evidence",
        validation_result=validation_result,
        failure_reason=failure_reason,
        coherence_assertions=dict(sorted((coherence_assertions or {}).items())),
    )


def _lineage_valid(
    *,
    collection_root: Path,
    lineage_contract: LineageContract | None,
    payload: dict[str, Any] | None,
    validation_result: str,
    coherence_assertions: dict[str, str],
) -> CollectionLineageResult:
    return CollectionLineageResult(
        collection_root=str(collection_root),
        lineage_contract_id=(
            lineage_contract.lineage_contract_id
            if lineage_contract is not None
            else None
        ),
        lineage_contract_version=(
            str(payload.get("lineage_contract_version"))
            if isinstance(payload, dict) and payload.get("lineage_contract_version") is not None
            else None
        ),
        run_family_id=(
            str(payload.get("run_family_id"))
            if isinstance(payload, dict) and payload.get("run_family_id") is not None
            else None
        ),
        validation_state="valid",
        validation_result=validation_result,
        failure_reason=None,
        coherence_assertions=dict(sorted(coherence_assertions.items())),
    )


def validate_collection_lineage(
    collection_root: str | Path,
    *,
    collection_result: CollectionContractResult,
    bundle_roots: dict[str, Path],
) -> CollectionLineageResult:
    root = Path(collection_root)
    if collection_result.layout_mode == "legacy_flat_fallback":
        return _lineage_valid(
            collection_root=root,
            lineage_contract=None,
            payload=None,
            validation_result="lineage_not_required_legacy_flat_fallback",
            coherence_assertions={"lineage_validation_mode": "legacy_flat_fallback"},
        )
    if not collection_result.valid:
        return _lineage_invalid(
            collection_root=root,
            validation_result="collection_validation_failed",
            failure_reason=collection_result.failure_reason or collection_result.validation_result,
        )

    lineage_path = root / PAPER2_ACCEPTANCE_LINEAGE_MANIFEST_FILENAME
    if not lineage_path.exists():
        return _lineage_invalid(
            collection_root=root,
            validation_result="lineage_manifest_missing",
            failure_reason="assembled_collection_requires_lineage_manifest",
        )
    lineage_contract, schema_failure = _load_lineage_contract()
    if schema_failure is not None or lineage_contract is None:
        return _lineage_invalid(
            collection_root=root,
            validation_result=(schema_failure.validation_result if schema_failure is not None else "schema_invalid"),
            failure_reason=(schema_failure.failure_reason if schema_failure is not None else "lineage_schema_load_failed"),
        )
    try:
        payload = json.loads(lineage_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return _lineage_invalid(
            collection_root=root,
            lineage_contract=lineage_contract,
            validation_result="lineage_manifest_invalid_json",
            failure_reason=f"json_decode_error:{exc.msg}",
        )
    validator = Draft7Validator(lineage_contract.schema)
    errors = sorted(
        validator.iter_errors(payload),
        key=lambda item: (list(item.absolute_path), item.message),
    )
    if errors:
        first = errors[0]
        location = ".".join(str(part) for part in first.absolute_path) or "$"
        return _lineage_invalid(
            collection_root=root,
            lineage_contract=lineage_contract,
            payload=payload if isinstance(payload, dict) else None,
            validation_result="lineage_schema_invalid",
            failure_reason=f"{location}:{first.message}",
        )
    if not isinstance(payload, dict):
        return _lineage_invalid(
            collection_root=root,
            lineage_contract=lineage_contract,
            validation_result="lineage_schema_invalid",
            failure_reason="lineage_manifest_not_object",
        )
    if payload.get("lineage_contract_version") != lineage_contract.expected_lineage_contract_version:
        return _lineage_invalid(
            collection_root=root,
            lineage_contract=lineage_contract,
            payload=payload,
            validation_result="lineage_contract_version_invalid",
            failure_reason="unexpected_lineage_contract_version",
        )

    collection_manifest_path = root / PAPER2_ACCEPTANCE_INPUT_MANIFEST_FILENAME
    if not collection_manifest_path.exists():
        return _lineage_invalid(
            collection_root=root,
            lineage_contract=lineage_contract,
            payload=payload,
            validation_result="collection_manifest_missing",
            failure_reason="collection_manifest_missing_for_lineage_validation",
        )
    collection_payload = json.loads(collection_manifest_path.read_text(encoding="utf-8"))
    if payload.get("collection_contract_id") != collection_payload.get("collection_contract_id"):
        return _lineage_invalid(
            collection_root=root,
            lineage_contract=lineage_contract,
            payload=payload,
            validation_result="lineage_collection_binding_invalid",
            failure_reason="collection_contract_id_mismatch",
        )
    if payload.get("collection_contract_version") != collection_payload.get("collection_contract_version"):
        return _lineage_invalid(
            collection_root=root,
            lineage_contract=lineage_contract,
            payload=payload,
            validation_result="lineage_collection_binding_invalid",
            failure_reason="collection_contract_version_mismatch",
        )
    if payload.get("collection_manifest_sha256") != _sha256_file(collection_manifest_path):
        return _lineage_invalid(
            collection_root=root,
            lineage_contract=lineage_contract,
            payload=payload,
            validation_result="collection_manifest_sha256_mismatch",
            failure_reason="collection_manifest_sha256_mismatch",
        )

    raw_bundles = payload.get("bundles")
    if not isinstance(raw_bundles, list):
        return _lineage_invalid(
            collection_root=root,
            lineage_contract=lineage_contract,
            payload=payload,
            validation_result="lineage_bundles_invalid",
            failure_reason="lineage_bundles_not_list",
        )
    lineage_bundles_by_slot: dict[str, dict[str, Any]] = {}
    for item in raw_bundles:
        if not isinstance(item, dict):
            return _lineage_invalid(
                collection_root=root,
                lineage_contract=lineage_contract,
                payload=payload,
                validation_result="lineage_bundles_invalid",
                failure_reason="lineage_bundle_entry_not_object",
            )
        slot = item.get("bundle_slot")
        if not isinstance(slot, str):
            return _lineage_invalid(
                collection_root=root,
                lineage_contract=lineage_contract,
                payload=payload,
                validation_result="lineage_bundles_invalid",
                failure_reason="lineage_bundle_slot_missing",
            )
        if slot in lineage_bundles_by_slot:
            return _lineage_invalid(
                collection_root=root,
                lineage_contract=lineage_contract,
                payload=payload,
                validation_result="duplicate_bundle_slot",
                failure_reason=f"duplicate_bundle_slot:{slot}",
            )
        lineage_bundles_by_slot[slot] = item

    collection_bundles = collection_payload.get("bundles")
    if not isinstance(collection_bundles, list):
        return _lineage_invalid(
            collection_root=root,
            lineage_contract=lineage_contract,
            payload=payload,
            validation_result="lineage_collection_binding_invalid",
            failure_reason="collection_bundles_missing",
        )
    collection_bundles_by_slot = {
        str(item.get("bundle_slot")): item
        for item in collection_bundles
        if isinstance(item, dict) and item.get("bundle_slot") is not None
    }
    if set(lineage_bundles_by_slot) != set(collection_bundles_by_slot):
        return _lineage_invalid(
            collection_root=root,
            lineage_contract=lineage_contract,
            payload=payload,
            validation_result="lineage_bundle_slots_mismatch",
            failure_reason="lineage_bundle_slots_mismatch_with_collection_manifest",
        )

    available_revisions: set[str] = set()
    has_available = False
    has_unavailable = False
    for slot in _COLLECTION_BUNDLE_SLOTS:
        lineage_entry = lineage_bundles_by_slot.get(slot)
        collection_entry = collection_bundles_by_slot.get(slot)
        if lineage_entry is None or collection_entry is None:
            return _lineage_invalid(
                collection_root=root,
                lineage_contract=lineage_contract,
                payload=payload,
                validation_result="lineage_bundle_slots_mismatch",
                failure_reason=f"lineage_bundle_slot_missing:{slot}",
            )
        bundle_root = bundle_roots[slot]
        provenance_payload, _, provenance_validation, provenance_failure = _load_validated_provenance_payload(bundle_root)
        if provenance_validation is not None or provenance_payload is None:
            return _lineage_invalid(
                collection_root=root,
                lineage_contract=lineage_contract,
                payload=payload,
                validation_result="lineage_bundle_provenance_invalid",
                failure_reason=provenance_failure or provenance_validation or f"bundle_provenance_missing:{slot}",
            )
        if lineage_entry.get("relative_path") != collection_entry.get("relative_path"):
            return _lineage_invalid(
                collection_root=root,
                lineage_contract=lineage_contract,
                payload=payload,
                validation_result="lineage_collection_binding_invalid",
                failure_reason=f"{slot}:relative_path_mismatch",
            )
        for field_name in (
            "bundle_contract_id",
            "bundle_contract_version",
            "bundle_kind",
            "producer_id",
            "producer_version",
            "run_id",
            "source_revision_state",
            "provenance_sidecar_filename",
        ):
            if lineage_entry.get(field_name) != collection_entry.get(field_name):
                return _lineage_invalid(
                    collection_root=root,
                    lineage_contract=lineage_contract,
                    payload=payload,
                    validation_result="lineage_collection_binding_invalid",
                    failure_reason=f"{slot}:{field_name}_mismatch_with_collection_manifest",
                )
        if lineage_entry.get("bundle_contract_id") != provenance_payload.get("bundle_contract_id"):
            return _lineage_invalid(
                collection_root=root,
                lineage_contract=lineage_contract,
                payload=payload,
                validation_result="lineage_bundle_metadata_mismatch",
                failure_reason=f"{slot}:bundle_contract_id_mismatch",
            )
        if lineage_entry.get("bundle_contract_version") != provenance_payload.get("bundle_contract_version"):
            return _lineage_invalid(
                collection_root=root,
                lineage_contract=lineage_contract,
                payload=payload,
                validation_result="lineage_bundle_metadata_mismatch",
                failure_reason=f"{slot}:bundle_contract_version_mismatch",
            )
        if lineage_entry.get("bundle_kind") != provenance_payload.get("bundle_kind"):
            return _lineage_invalid(
                collection_root=root,
                lineage_contract=lineage_contract,
                payload=payload,
                validation_result="lineage_bundle_metadata_mismatch",
                failure_reason=f"{slot}:bundle_kind_mismatch",
            )
        if lineage_entry.get("producer_id") != provenance_payload.get("producer_id"):
            return _lineage_invalid(
                collection_root=root,
                lineage_contract=lineage_contract,
                payload=payload,
                validation_result="lineage_bundle_metadata_mismatch",
                failure_reason=f"{slot}:producer_id_mismatch",
            )
        if lineage_entry.get("run_id") != provenance_payload.get("run_id"):
            return _lineage_invalid(
                collection_root=root,
                lineage_contract=lineage_contract,
                payload=payload,
                validation_result="lineage_bundle_metadata_mismatch",
                failure_reason=f"{slot}:run_id_mismatch",
            )
        source_context = provenance_payload.get("source_context") or {}
        if lineage_entry.get("source_revision_state") != source_context.get("source_revision_state"):
            return _lineage_invalid(
                collection_root=root,
                lineage_contract=lineage_contract,
                payload=payload,
                validation_result="lineage_bundle_metadata_mismatch",
                failure_reason=f"{slot}:source_revision_state_mismatch",
            )
        if lineage_entry.get("source_revision") != source_context.get("source_revision"):
            return _lineage_invalid(
                collection_root=root,
                lineage_contract=lineage_contract,
                payload=payload,
                validation_result="lineage_bundle_metadata_mismatch",
                failure_reason=f"{slot}:source_revision_mismatch",
            )
        lineage_fingerprint = lineage_entry.get("parameter_fingerprint_sha256")
        provenance_fingerprint = provenance_payload.get("parameter_fingerprint_sha256")
        if lineage_fingerprint != provenance_fingerprint:
            return _lineage_invalid(
                collection_root=root,
                lineage_contract=lineage_contract,
                payload=payload,
                validation_result="lineage_bundle_metadata_mismatch",
                failure_reason=f"{slot}:parameter_fingerprint_sha256_mismatch",
            )
        provenance_path = bundle_root / ARTIFACT_BUNDLE_PROVENANCE_FILENAME
        if lineage_entry.get("bundle_provenance_sha256") != _sha256_file(provenance_path):
            return _lineage_invalid(
                collection_root=root,
                lineage_contract=lineage_contract,
                payload=payload,
                validation_result="bundle_provenance_sha256_mismatch",
                failure_reason=f"{slot}:bundle_provenance_sha256_mismatch",
            )
        state = source_context.get("source_revision_state")
        if state == "available":
            has_available = True
            revision = source_context.get("source_revision")
            if isinstance(revision, str) and revision:
                available_revisions.add(revision)
        if state == "unavailable":
            has_unavailable = True

    coherence_assertions = payload.get("coherence_assertions")
    if not isinstance(coherence_assertions, dict):
        return _lineage_invalid(
            collection_root=root,
            lineage_contract=lineage_contract,
            payload=payload,
            validation_result="lineage_coherence_invalid",
            failure_reason="coherence_assertions_not_object",
        )
    expected_revision_state = "all_unavailable"
    if has_available and has_unavailable:
        expected_revision_state = "mixed_available_unavailable"
    elif has_available:
        expected_revision_state = "coherent"
    if len(available_revisions) > 1:
        return _lineage_invalid(
            collection_root=root,
            lineage_contract=lineage_contract,
            payload=payload,
            validation_result="source_revision_incoherent",
            failure_reason="source_revision_available_inconsistent",
            coherence_assertions={
                "source_revision_coherence_state": "incoherent",
                **{k: str(v) for k, v in coherence_assertions.items()},
            },
        )
    expected_assertions = {
        "source_revision_coherence_state": expected_revision_state,
        "bundle_slot_uniqueness_state": "unique",
        "producer_compatibility_state": "validated_by_bundle_contracts",
        "collection_binding_state": "collection_manifest_sha256_bound",
        "lineage_validation_mode": "assembled_collection_v1",
    }
    for key, expected_value in expected_assertions.items():
        if coherence_assertions.get(key) != expected_value:
            return _lineage_invalid(
                collection_root=root,
                lineage_contract=lineage_contract,
                payload=payload,
                validation_result="lineage_coherence_invalid",
                failure_reason=f"coherence_assertion_mismatch:{key}",
                coherence_assertions={k: str(v) for k, v in coherence_assertions.items() if isinstance(v, (str, int, float, bool))},
            )

    expected_run_family_id = _sha256_bytes(
        _canonical_json_bytes(
            {
                "collection_manifest_sha256": payload.get("collection_manifest_sha256"),
                "bundles": raw_bundles,
            }
        )
    )
    if payload.get("run_family_id") != expected_run_family_id:
        return _lineage_invalid(
            collection_root=root,
            lineage_contract=lineage_contract,
            payload=payload,
            validation_result="run_family_id_mismatch",
            failure_reason="run_family_id_mismatch",
            coherence_assertions={k: str(v) for k, v in coherence_assertions.items()},
        )

    return _lineage_valid(
        collection_root=root,
        lineage_contract=lineage_contract,
        payload=payload,
        validation_result="lineage_contract_valid",
        coherence_assertions={k: str(v) for k, v in coherence_assertions.items()},
    )


def validate_bundle_root(
    bundle_root: str | Path,
    *,
    expected_artifact_kind: str | None = None,
    expected_artifact_path: str | Path | None = None,
) -> BundleContractResult:
    root = Path(bundle_root)
    provenance_payload, provenance_contract, validation_result, failure_reason = _load_validated_provenance_payload(root)
    if validation_result is not None or provenance_contract is None or provenance_payload is None:
        return _bundle_invalid(
            bundle_root=root,
            provenance_contract=provenance_contract,
            provenance_payload=provenance_payload,
            validation_result=validation_result or "provenance_missing",
            failure_reason=failure_reason or "unknown_provenance_validation_failure",
        )

    bundle_contract_id = provenance_payload.get("bundle_contract_id")
    bundle_contract_version = provenance_payload.get("bundle_contract_version")
    bundle_kind = provenance_payload.get("bundle_kind")
    if not isinstance(bundle_contract_id, str) or not isinstance(bundle_contract_version, str):
        return _bundle_invalid(
            bundle_root=root,
            provenance_contract=provenance_contract,
            provenance_payload=provenance_payload,
            validation_result="bundle_contract_binding_missing",
            failure_reason="bundle_contract_id_or_version_missing",
        )
    bundle_contract, schema_failure = _load_bundle_contract(bundle_contract_id, bundle_contract_version)
    if schema_failure is not None or bundle_contract is None:
        return _bundle_invalid(
            bundle_root=root,
            provenance_contract=provenance_contract,
            provenance_payload=provenance_payload,
            validation_result=(schema_failure.validation_result if schema_failure is not None else "bundle_schema_missing"),
            failure_reason=(schema_failure.failure_reason if schema_failure is not None else "bundle_contract_load_failed"),
        )
    if bundle_contract.bundle_contract_version != bundle_contract_version:
        return _bundle_invalid(
            bundle_root=root,
            provenance_contract=provenance_contract,
            provenance_payload=provenance_payload,
            validation_result="bundle_contract_version_invalid",
            failure_reason="unexpected_bundle_contract_version",
            bundle_contract=bundle_contract,
        )
    if bundle_kind != bundle_contract.bundle_kind:
        return _bundle_invalid(
            bundle_root=root,
            provenance_contract=provenance_contract,
            provenance_payload=provenance_payload,
            validation_result="bundle_kind_mismatch",
            failure_reason="bundle_kind_inconsistent_with_contract",
            bundle_contract=bundle_contract,
        )
    if bundle_contract.provenance_sidecar_filename != ARTIFACT_BUNDLE_PROVENANCE_FILENAME:
        return _bundle_invalid(
            bundle_root=root,
            provenance_contract=provenance_contract,
            provenance_payload=provenance_payload,
            validation_result="bundle_sidecar_filename_invalid",
            failure_reason="unsupported_provenance_sidecar_filename",
            bundle_contract=bundle_contract,
        )
    producer_id = provenance_payload.get("producer_id")
    producer_compatibility_state = "allowed"
    if producer_id not in bundle_contract.allowed_producer_ids:
        producer_compatibility_state = "not_allowed"
        return _bundle_invalid(
            bundle_root=root,
            provenance_contract=provenance_contract,
            provenance_payload=provenance_payload,
            validation_result="producer_id_not_allowed",
            failure_reason=f"producer_id_not_allowed:{producer_id}",
            bundle_contract=bundle_contract,
            producer_compatibility_state=producer_compatibility_state,
        )

    contract_specs = {
        spec.artifact_kind: spec
        for spec in bundle_contract.required_output_artifacts + bundle_contract.optional_output_artifacts
    }
    if expected_artifact_kind is not None and expected_artifact_kind not in contract_specs:
        return _bundle_invalid(
            bundle_root=root,
            provenance_contract=provenance_contract,
            provenance_payload=provenance_payload,
            validation_result="artifact_not_listed_in_bundle_contract",
            failure_reason=f"artifact_not_listed_in_bundle_contract:{expected_artifact_kind}",
            bundle_contract=bundle_contract,
            producer_compatibility_state=producer_compatibility_state,
        )

    output_entries = provenance_payload.get("output_artifacts", [])
    if not isinstance(output_entries, list):
        return _bundle_invalid(
            bundle_root=root,
            provenance_contract=provenance_contract,
            provenance_payload=provenance_payload,
            validation_result="provenance_output_invalid",
            failure_reason="output_artifacts_not_list",
            bundle_contract=bundle_contract,
            producer_compatibility_state=producer_compatibility_state,
        )
    entries_by_key: dict[tuple[str, str], list[dict[str, Any]]] = {}
    for item in output_entries:
        if isinstance(item, dict):
            key = (str(item.get("artifact_kind")), str(item.get("relative_path")))
            entries_by_key.setdefault(key, []).append(item)

    required_artifacts_status: dict[str, str] = {}
    for spec in bundle_contract.required_output_artifacts:
        matching_entries = entries_by_key.get((spec.artifact_kind, spec.relative_path), [])
        artifact_path = root / spec.relative_path
        if not artifact_path.exists():
            required_artifacts_status[spec.artifact_kind] = "missing_artifact"
            return _bundle_invalid(
                bundle_root=root,
                provenance_contract=provenance_contract,
                provenance_payload=provenance_payload,
                validation_result="required_artifact_missing",
                failure_reason=f"required_artifact_missing:{spec.relative_path}",
                bundle_contract=bundle_contract,
                required_artifacts_status=required_artifacts_status,
                producer_compatibility_state=producer_compatibility_state,
            )
        if len(matching_entries) != 1:
            required_artifacts_status[spec.artifact_kind] = "insufficient_evidence"
            return _bundle_invalid(
                bundle_root=root,
                provenance_contract=provenance_contract,
                provenance_payload=provenance_payload,
                validation_result="required_artifact_provenance_missing",
                failure_reason=f"required_artifact_not_registered:{spec.relative_path}",
                bundle_contract=bundle_contract,
                required_artifacts_status=required_artifacts_status,
                producer_compatibility_state=producer_compatibility_state,
            )
        entry = matching_entries[0]
        if entry.get("schema_id") != spec.expected_schema_id or entry.get("schema_version") != spec.expected_schema_version:
            required_artifacts_status[spec.artifact_kind] = "insufficient_evidence"
            return _bundle_invalid(
                bundle_root=root,
                provenance_contract=provenance_contract,
                provenance_payload=provenance_payload,
                validation_result="required_artifact_schema_ref_mismatch",
                failure_reason=f"required_artifact_schema_ref_mismatch:{spec.artifact_kind}",
                bundle_contract=bundle_contract,
                required_artifacts_status=required_artifacts_status,
                producer_compatibility_state=producer_compatibility_state,
            )
        required_artifacts_status[spec.artifact_kind] = "present"

    if expected_artifact_kind is not None and expected_artifact_path is not None:
        relative_path = _relative_to_bundle_root(root, Path(expected_artifact_path))
        spec = contract_specs[expected_artifact_kind]
        if relative_path != spec.relative_path:
            return _bundle_invalid(
                bundle_root=root,
                provenance_contract=provenance_contract,
                provenance_payload=provenance_payload,
                validation_result="artifact_relative_path_mismatch",
                failure_reason=f"artifact_relative_path_mismatch:{relative_path}",
                bundle_contract=bundle_contract,
                required_artifacts_status=required_artifacts_status,
                producer_compatibility_state=producer_compatibility_state,
            )

    known_consumed_paths = _known_consumed_relative_paths()
    allowed_relative_paths = {spec.relative_path for spec in contract_specs.values()}
    for relative_path, artifact_kind in known_consumed_paths.items():
        if artifact_kind in contract_specs:
            continue
        if (root / relative_path).exists():
            return _bundle_invalid(
                bundle_root=root,
                provenance_contract=provenance_contract,
                provenance_payload=provenance_payload,
                validation_result="consumed_artifact_not_listed_in_bundle_contract",
                failure_reason=f"consumed_artifact_not_listed_in_bundle_contract:{relative_path}",
                bundle_contract=bundle_contract,
                required_artifacts_status=required_artifacts_status,
                producer_compatibility_state=producer_compatibility_state,
            )

    if not bundle_contract.allow_extra_unconsumed_outputs:
        for item in output_entries:
            if not isinstance(item, dict):
                continue
            relative_path = item.get("relative_path")
            if isinstance(relative_path, str) and relative_path not in allowed_relative_paths:
                return _bundle_invalid(
                    bundle_root=root,
                    provenance_contract=provenance_contract,
                    provenance_payload=provenance_payload,
                    validation_result="unexpected_bundle_output",
                    failure_reason=f"unexpected_bundle_output:{relative_path}",
                    bundle_contract=bundle_contract,
                    required_artifacts_status=required_artifacts_status,
                    producer_compatibility_state=producer_compatibility_state,
                )

    return _bundle_valid(
        bundle_root=root,
        provenance_payload=provenance_payload,
        provenance_contract=provenance_contract,
        bundle_contract=bundle_contract,
        required_artifacts_status=required_artifacts_status,
        producer_compatibility_state=producer_compatibility_state,
    )


def _validate_required_provenance(result: ArtifactContractResult) -> ArtifactContractResult:
    if result.validation_state == "missing_artifact":
        return result

    artifact_path = Path(result.path)
    bundle_result = validate_bundle_root(
        artifact_path.parent,
        expected_artifact_kind=result.artifact_kind,
        expected_artifact_path=artifact_path,
    )
    if not bundle_result.valid:
        return _with_bundle_context(
            _insufficient(
                contract_id=result.contract_id,
                artifact_kind=result.artifact_kind,
                artifact_path=result.path,
                expected_version=result.expected_contract_version,
                read_version=result.read_contract_version,
                validation_result="bundle_validation_failed",
                failure_reason=bundle_result.failure_reason or bundle_result.validation_result,
                schema_id=result.schema_id,
                schema_version=result.schema_version,
                schema_path=result.schema_path,
                payload=result.payload,
                rows=result.rows,
            ),
            bundle_result,
        )

    provenance_payload, provenance_contract, validation_result, failure_reason = _load_validated_provenance_payload(
        artifact_path.parent
    )
    if validation_result is not None or provenance_contract is None or provenance_payload is None:
        return _with_bundle_context(
            _insufficient(
                contract_id=result.contract_id,
                artifact_kind=result.artifact_kind,
                artifact_path=result.path,
                expected_version=result.expected_contract_version,
                read_version=result.read_contract_version,
                validation_result=validation_result or "provenance_missing",
                failure_reason=failure_reason or "unknown_provenance_validation_failure",
                schema_id=result.schema_id,
                schema_version=result.schema_version,
                schema_path=result.schema_path,
                payload=result.payload,
                rows=result.rows,
            ),
            bundle_result,
        )

    relative_path = _relative_to_bundle_root(artifact_path.parent, artifact_path)
    output_artifacts = provenance_payload.get("output_artifacts", [])
    matching_outputs = [
        item
        for item in output_artifacts
        if item.get("artifact_kind") == result.artifact_kind and item.get("relative_path") == relative_path
    ]
    if not matching_outputs:
        return _with_bundle_context(
            _insufficient(
                contract_id=result.contract_id,
                artifact_kind=result.artifact_kind,
                artifact_path=result.path,
                expected_version=result.expected_contract_version,
                read_version=result.read_contract_version,
                validation_result="provenance_output_missing",
                failure_reason=f"output_artifact_not_registered:{relative_path}",
                schema_id=result.schema_id,
                schema_version=result.schema_version,
                schema_path=result.schema_path,
                payload=result.payload,
                rows=result.rows,
            ),
            bundle_result,
        )
    if len(matching_outputs) != 1:
        return _with_bundle_context(
            _insufficient(
                contract_id=result.contract_id,
                artifact_kind=result.artifact_kind,
                artifact_path=result.path,
                expected_version=result.expected_contract_version,
                read_version=result.read_contract_version,
                validation_result="provenance_output_ambiguous",
                failure_reason=f"multiple_output_entries:{relative_path}",
                schema_id=result.schema_id,
                schema_version=result.schema_version,
                schema_path=result.schema_path,
                payload=result.payload,
                rows=result.rows,
            ),
            bundle_result,
        )
    output_entry = matching_outputs[0]
    if output_entry.get("schema_id") != result.schema_id or output_entry.get("schema_version") != result.schema_version:
        return _with_bundle_context(
            _insufficient(
                contract_id=result.contract_id,
                artifact_kind=result.artifact_kind,
                artifact_path=result.path,
                expected_version=result.expected_contract_version,
                read_version=result.read_contract_version,
                validation_result="provenance_schema_ref_mismatch",
                failure_reason=f"registered_schema_ref={output_entry.get('schema_id')}:{output_entry.get('schema_version')}",
                schema_id=result.schema_id,
                schema_version=result.schema_version,
                schema_path=result.schema_path,
                payload=result.payload,
                rows=result.rows,
            ),
            bundle_result,
        )
    actual_sha256 = _sha256_file(artifact_path)
    if output_entry.get("sha256") != actual_sha256:
        return _with_bundle_context(
            _insufficient(
                contract_id=result.contract_id,
                artifact_kind=result.artifact_kind,
                artifact_path=result.path,
                expected_version=result.expected_contract_version,
                read_version=result.read_contract_version,
                validation_result="provenance_output_sha256_mismatch",
                failure_reason="output_sha256_mismatch",
                schema_id=result.schema_id,
                schema_version=result.schema_version,
                schema_path=result.schema_path,
                payload=result.payload,
                rows=result.rows,
            ),
            bundle_result,
        )

    return _with_bundle_context(
        _with_provenance(
            result,
            provenance_schema_id=provenance_contract.schema_id,
            provenance_schema_version=provenance_contract.schema_version,
            provenance_schema_path=provenance_contract.schema_path,
            producer_id=str(provenance_payload.get("producer_id")),
            producer_version=str(provenance_payload.get("producer_version")),
            run_id=str(provenance_payload.get("run_id")),
            generated_at_utc=str(provenance_payload.get("generated_at_utc")),
            completed_at_utc=str(provenance_payload.get("completed_at_utc")),
            source_revision_state=str((provenance_payload.get("source_context") or {}).get("source_revision_state")),
            output_sha256=actual_sha256,
        ),
        bundle_result,
    )


def validate_json_artifact(path: str | Path | None, artifact_key: str) -> ArtifactContractResult:
    resolved_artifact_path = "<unspecified>" if path is None else str(Path(path))
    if path is None or not Path(path).exists():
        return _missing_artifact(
            contract_id=f"paper2.{artifact_key}.contract",
            artifact_kind=artifact_key,
            artifact_path=resolved_artifact_path,
            expected_version=None,
            schema_id=None,
            schema_version=None,
            schema_path=None,
        )
    contract, schema_failure = _load_json_contract(artifact_key)
    if schema_failure is not None:
        return _insufficient(
            contract_id=f"paper2.{artifact_key}.contract",
            artifact_kind=artifact_key,
            artifact_path=resolved_artifact_path,
            expected_version=None,
            read_version=None,
            validation_result=schema_failure.validation_result,
            failure_reason=schema_failure.failure_reason,
            schema_id=None,
            schema_version=None,
            schema_path=schema_failure.schema_path,
        )
    assert contract is not None
    target = Path(path)
    try:
        payload = json.loads(target.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return _insufficient(
            contract_id=contract.contract_id,
            artifact_kind=contract.artifact_kind,
            artifact_path=str(target),
            expected_version=contract.expected_contract_version,
            read_version=None,
            validation_result="invalid_json",
            failure_reason=f"json_decode_error:{exc.msg}",
            schema_id=contract.schema_id,
            schema_version=contract.schema_version,
            schema_path=contract.schema_path,
        )
    validator = Draft7Validator(contract.schema)
    errors = sorted(validator.iter_errors(payload), key=lambda item: (list(item.absolute_path), item.message))
    if errors:
        first = errors[0]
        location = ".".join(str(part) for part in first.absolute_path) or "$"
        return _insufficient(
            contract_id=contract.contract_id,
            artifact_kind=contract.artifact_kind,
            artifact_path=str(target),
            expected_version=contract.expected_contract_version,
            read_version=str(payload.get("contract_version")) if isinstance(payload, dict) else None,
            validation_result="schema_invalid",
            failure_reason=f"{location}:{first.message}",
            schema_id=contract.schema_id,
            schema_version=contract.schema_version,
            schema_path=contract.schema_path,
            payload=payload if isinstance(payload, dict) else None,
        )
    if not isinstance(payload, dict):
        return _insufficient(
            contract_id=contract.contract_id,
            artifact_kind=contract.artifact_kind,
            artifact_path=str(target),
            expected_version=contract.expected_contract_version,
            read_version=None,
            validation_result="schema_invalid",
            failure_reason="payload_not_object",
            schema_id=contract.schema_id,
            schema_version=contract.schema_version,
            schema_path=contract.schema_path,
        )
    read_version = str(payload.get("contract_version")) if payload.get("contract_version") is not None else None
    if contract.expected_contract_version is not None and read_version != contract.expected_contract_version:
        return _insufficient(
            contract_id=contract.contract_id,
            artifact_kind=contract.artifact_kind,
            artifact_path=str(target),
            expected_version=contract.expected_contract_version,
            read_version=read_version,
            validation_result="contract_version_invalid",
            failure_reason="unexpected_contract_version",
            schema_id=contract.schema_id,
            schema_version=contract.schema_version,
            schema_path=contract.schema_path,
            payload=payload,
        )
    return _validate_required_provenance(
        _valid(
        contract_id=contract.contract_id,
        artifact_kind=contract.artifact_kind,
        artifact_path=str(target),
        expected_version=contract.expected_contract_version,
        schema_id=contract.schema_id,
        schema_version=contract.schema_version,
        schema_path=contract.schema_path,
        read_version=read_version,
        payload=payload,
        )
    )


def _validate_csv_row_types(row: dict[str, str], contract: CsvContract, row_number: int) -> str | None:
    for column, allowed in (contract.enum_columns or {}).items():
        if column not in row:
            continue
        value = row.get(column)
        if value in (None, ""):
            return f"row_{row_number}:{column}:missing_value"
        if value not in allowed:
            return f"row_{row_number}:{column}:unexpected_value:{value}"
    for column in contract.integer_columns:
        value = row.get(column)
        if value in (None, ""):
            continue
        try:
            int(value)
        except ValueError:
            return f"row_{row_number}:{column}:invalid_integer"
    for column in contract.float_columns:
        value = row.get(column)
        if value in (None, ""):
            continue
        try:
            float(value)
        except ValueError:
            return f"row_{row_number}:{column}:invalid_float"
    if contract.expected_metric is not None and "metric" in row:
        metric_value = row.get("metric")
        if metric_value not in (contract.expected_metric, None, ""):
            return f"row_{row_number}:metric:unexpected_value:{metric_value}"
    return None


def validate_csv_artifact(path: str | Path | None, artifact_key: str) -> ArtifactContractResult:
    resolved_artifact_path = "<unspecified>" if path is None else str(Path(path))
    if path is None or not Path(path).exists():
        return _missing_artifact(
            contract_id=f"paper2.{artifact_key}.contract",
            artifact_kind=artifact_key,
            artifact_path=resolved_artifact_path,
            expected_version=None,
            schema_id=None,
            schema_version=None,
            schema_path=None,
        )
    contract, schema_failure = _load_csv_contract(artifact_key)
    if schema_failure is not None:
        return _insufficient(
            contract_id=f"paper2.{artifact_key}.contract",
            artifact_kind=artifact_key,
            artifact_path=resolved_artifact_path,
            expected_version=None,
            read_version=None,
            validation_result=schema_failure.validation_result,
            failure_reason=schema_failure.failure_reason,
            schema_id=None,
            schema_version=None,
            schema_path=schema_failure.schema_path,
        )
    assert contract is not None
    target = Path(path)
    with target.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        fieldnames = tuple(reader.fieldnames or ())
        if not fieldnames:
            return _insufficient(
                contract_id=contract.contract_id,
                artifact_kind=contract.artifact_kind,
                artifact_path=str(target),
                expected_version=None,
                read_version=None,
                validation_result="missing_header",
                failure_reason="csv_header_missing",
                schema_id=contract.schema_id,
                schema_version=contract.schema_version,
                schema_path=contract.schema_path,
            )
        missing_columns = [column for column in contract.required_columns if column not in fieldnames]
        if missing_columns:
            return _insufficient(
                contract_id=contract.contract_id,
                artifact_kind=contract.artifact_kind,
                artifact_path=str(target),
                expected_version=None,
                read_version=None,
                validation_result="missing_required_columns",
                failure_reason=",".join(missing_columns),
                schema_id=contract.schema_id,
                schema_version=contract.schema_version,
                schema_path=contract.schema_path,
            )
        if not contract.allow_extra_columns:
            extra_columns = sorted(column for column in fieldnames if column not in contract.required_columns)
            if extra_columns:
                return _insufficient(
                    contract_id=contract.contract_id,
                    artifact_kind=contract.artifact_kind,
                    artifact_path=str(target),
                    expected_version=None,
                    read_version=None,
                    validation_result="unexpected_extra_columns",
                    failure_reason=",".join(extra_columns),
                    schema_id=contract.schema_id,
                    schema_version=contract.schema_version,
                    schema_path=contract.schema_path,
                )
        rows = tuple(reader)

    if not rows:
        return _validate_required_provenance(
            _not_run(
            contract_id=contract.contract_id,
            artifact_kind=contract.artifact_kind,
            artifact_path=str(target),
            expected_version=None,
            schema_id=contract.schema_id,
            schema_version=contract.schema_version,
            schema_path=contract.schema_path,
            )
        )

    seen_keys: set[tuple[str, ...]] = set()
    for row_number, row in enumerate(rows, start=2):
        failure = _validate_csv_row_types(row, contract, row_number)
        if failure is not None:
            return _insufficient(
                contract_id=contract.contract_id,
                artifact_kind=contract.artifact_kind,
                artifact_path=str(target),
                expected_version=None,
                read_version=None,
                validation_result="row_validation_failed",
                failure_reason=failure,
                schema_id=contract.schema_id,
                schema_version=contract.schema_version,
                schema_path=contract.schema_path,
                rows=rows,
            )
        if contract.unique_by is not None:
            key = tuple(row.get(column, "") for column in contract.unique_by)
            if key in seen_keys:
                return _insufficient(
                    contract_id=contract.contract_id,
                    artifact_kind=contract.artifact_kind,
                    artifact_path=str(target),
                    expected_version=None,
                    read_version=None,
                    validation_result="duplicate_granularity",
                    failure_reason=";".join(f"{column}={row.get(column, '')}" for column in contract.unique_by),
                    schema_id=contract.schema_id,
                    schema_version=contract.schema_version,
                    schema_path=contract.schema_path,
                    rows=rows,
                )
            seen_keys.add(key)

    return _validate_required_provenance(
        _valid(
        contract_id=contract.contract_id,
        artifact_kind=contract.artifact_kind,
        artifact_path=str(target),
        expected_version=None,
        schema_id=contract.schema_id,
        schema_version=contract.schema_version,
        schema_path=contract.schema_path,
        read_version=None,
        rows=rows,
        )
    )


def _collection_root_from_bundle_roots(bundle_roots: dict[str, Path]) -> Path:
    absolute_roots = [str(path.resolve()) for path in bundle_roots.values()]
    if not absolute_roots:
        return Path.cwd()
    return Path(os.path.commonpath(absolute_roots))


def validate_acceptance_snapshot_artifacts(
    *,
    bootstrap_settings_manifest_path: str | Path,
    profile_likelihood_settings_manifest_path: str | Path,
    al_forecast_metrics_path: str | Path,
    se_forecast_metrics_path: str | Path,
    low_confidence_summary_path: str | Path,
    identifiability_summary_path: str | Path,
    ranking_stability_table_path: str | Path | None = None,
    ranking_block_reasons_path: str | Path | None = None,
    treatment_provenance_manifest_path: str | Path | None = None,
    parameter_recovery_error_path: str | Path | None = None,
    synthetic_recovery_results_path: str | Path | None = None,
    recovery_block_reasons_path: str | Path | None = None,
    replay_design_manifest_path: str | Path | None = None,
    synthetic_truth_manifest_path: str | Path | None = None,
) -> AcceptanceArtifactBundle:
    analysis_bundle_root = Path(bootstrap_settings_manifest_path).parent
    ranking_bundle_root = (
        Path(treatment_provenance_manifest_path).parent
        if treatment_provenance_manifest_path is not None
        else Path(ranking_stability_table_path).parent if ranking_stability_table_path is not None else analysis_bundle_root
    )
    synthetic_recovery_bundle_root = (
        Path(replay_design_manifest_path).parent
        if replay_design_manifest_path is not None
        else Path(parameter_recovery_error_path).parent if parameter_recovery_error_path is not None else analysis_bundle_root
    )
    bundle_roots = {
        "analysis_bundle": analysis_bundle_root,
        "ranking_bundle": ranking_bundle_root,
        "synthetic_recovery_bundle": synthetic_recovery_bundle_root,
    }
    collection = validate_collection_root(
        _collection_root_from_bundle_roots(bundle_roots),
        bundle_roots=bundle_roots,
    )
    lineage = validate_collection_lineage(
        _collection_root_from_bundle_roots(bundle_roots),
        collection_result=collection,
        bundle_roots=bundle_roots,
    )
    analysis_bundle = validate_bundle_root(
        analysis_bundle_root,
        expected_artifact_kind="bootstrap_settings_manifest",
        expected_artifact_path=bootstrap_settings_manifest_path,
    )
    ranking_bundle = validate_bundle_root(
        ranking_bundle_root,
        expected_artifact_kind="treatment_provenance_manifest",
        expected_artifact_path=treatment_provenance_manifest_path,
    )
    synthetic_recovery_bundle = validate_bundle_root(
        synthetic_recovery_bundle_root,
        expected_artifact_kind="replay_design_manifest",
        expected_artifact_path=replay_design_manifest_path,
    )

    def with_collection(result: ArtifactContractResult, bundle_slot: str) -> ArtifactContractResult:
        return _with_collection_context(result, collection_result=collection, bundle_slot=bundle_slot)

    def with_lineage(result: ArtifactContractResult) -> ArtifactContractResult:
        return _with_lineage_context(result, lineage_result=lineage)

    return AcceptanceArtifactBundle(
        collection=collection,
        lineage=lineage,
        analysis_bundle=analysis_bundle,
        ranking_bundle=ranking_bundle,
        synthetic_recovery_bundle=synthetic_recovery_bundle,
        bootstrap_settings_manifest=with_lineage(with_collection(validate_json_artifact(
            bootstrap_settings_manifest_path,
            "bootstrap_settings_manifest",
        ), "analysis_bundle")),
        profile_likelihood_settings_manifest=with_lineage(with_collection(validate_json_artifact(
            profile_likelihood_settings_manifest_path,
            "profile_likelihood_settings_manifest",
        ), "analysis_bundle")),
        al_forecast_metrics=with_lineage(with_collection(validate_csv_artifact(al_forecast_metrics_path, "al_forecast_metrics"), "analysis_bundle")),
        se_forecast_metrics=with_lineage(with_collection(validate_csv_artifact(se_forecast_metrics_path, "se_forecast_metrics"), "analysis_bundle")),
        low_confidence_summary=with_lineage(with_collection(validate_csv_artifact(low_confidence_summary_path, "low_confidence_summary"), "analysis_bundle")),
        identifiability_summary=with_lineage(with_collection(validate_csv_artifact(identifiability_summary_path, "identifiability_summary"), "analysis_bundle")),
        ranking_stability_table=with_lineage(with_collection(validate_csv_artifact(ranking_stability_table_path, "ranking_stability_table"), "ranking_bundle")),
        ranking_block_reasons=with_lineage(with_collection(validate_csv_artifact(ranking_block_reasons_path, "ranking_block_reasons"), "ranking_bundle")),
        treatment_provenance_manifest=with_lineage(with_collection(validate_json_artifact(
            treatment_provenance_manifest_path,
            "treatment_provenance_manifest",
        ), "ranking_bundle")),
        parameter_recovery_error=with_lineage(with_collection(validate_csv_artifact(parameter_recovery_error_path, "parameter_recovery_error"), "synthetic_recovery_bundle")),
        synthetic_recovery_results=with_lineage(with_collection(validate_csv_artifact(
            synthetic_recovery_results_path,
            "synthetic_recovery_results",
        ), "synthetic_recovery_bundle")),
        recovery_block_reasons=with_lineage(with_collection(validate_csv_artifact(
            recovery_block_reasons_path,
            "recovery_block_reasons",
        ), "synthetic_recovery_bundle")),
        replay_design_manifest=with_lineage(with_collection(validate_json_artifact(replay_design_manifest_path, "replay_design_manifest"), "synthetic_recovery_bundle")),
        synthetic_truth_manifest=with_lineage(with_collection(validate_json_artifact(synthetic_truth_manifest_path, "synthetic_truth_manifest"), "synthetic_recovery_bundle")),
    )
