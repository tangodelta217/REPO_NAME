from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from hashlib import sha256
import json
import os
from pathlib import Path
from typing import Any

from jsonschema import Draft7Validator

from myopia_twin.paper2.artifact_contracts import (
    ARTIFACT_BUNDLE_PROVENANCE_FILENAME,
    PAPER2_ACCEPTANCE_INPUT_MANIFEST_FILENAME,
    PAPER2_ACCEPTANCE_LINEAGE_MANIFEST_FILENAME,
    BundleContract,
    BundleContractResult,
    CollectionContractReference,
    get_bundle_contract,
    get_collection_contract,
    get_collection_contract_reference,
    get_lineage_contract,
    get_lineage_contract_reference,
    validate_bundle_root,
    validate_csv_artifact,
    validate_json_artifact,
)
from myopia_twin.paper2.artifact_provenance import file_sha256, producer_version

ASSEMBLER_ID = "myopia_twin.cli.assemble_paper2_acceptance_input"
LINEAGE_MODE = "assembled_collection_v1"
AGGREGATED_COLLECTION_ALLOW_LEGACY_FLAT_FALLBACK = False
_BUNDLE_SLOT_ORDER = (
    "analysis_bundle",
    "ranking_bundle",
    "synthetic_recovery_bundle",
)
_SLOT_BUNDLE_KIND = {
    "analysis_bundle": "paper2_analysis_bundle",
    "ranking_bundle": "paper2_ranking_bundle",
    "synthetic_recovery_bundle": "paper2_synthetic_recovery_bundle",
}


@dataclass(frozen=True)
class ValidatedBundleForAssembly:
    bundle_slot: str
    bundle_root: Path
    bundle_result: BundleContractResult
    bundle_contract: BundleContract
    provenance_payload: dict[str, Any]


@dataclass(frozen=True)
class AcceptanceInputAssemblyResult:
    output_root: Path
    manifest_path: Path
    manifest_payload: dict[str, Any]
    lineage_manifest_path: Path
    lineage_manifest_payload: dict[str, Any]
    dry_run: bool


def _utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _load_provenance_payload(bundle_root: Path) -> dict[str, Any]:
    provenance_path = bundle_root / ARTIFACT_BUNDLE_PROVENANCE_FILENAME
    return json.loads(provenance_path.read_text(encoding="utf-8"))


def _canonical_json_bytes(payload: dict[str, Any]) -> bytes:
    return (json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8")


def _sha256_bytes(data: bytes) -> str:
    return sha256(data).hexdigest()


def _validate_required_bundle_outputs(
    *,
    bundle_root: Path,
    bundle_contract: BundleContract,
) -> None:
    for spec in bundle_contract.required_output_artifacts:
        artifact_path = bundle_root / spec.relative_path
        if spec.relative_path.endswith(".json"):
            result = validate_json_artifact(artifact_path, spec.artifact_kind)
        elif spec.relative_path.endswith(".csv"):
            result = validate_csv_artifact(artifact_path, spec.artifact_kind)
        else:
            raise ValueError(f"unsupported_bundle_artifact_extension:{spec.relative_path}")
        if result.validation_state not in {"valid", "not_run"}:
            raise ValueError(
                f"bundle_artifact_invalid:{spec.artifact_kind}:{result.validation_state}:{result.validation_result}"
            )


def _validate_bundle_for_assembly(
    *,
    bundle_slot: str,
    bundle_root: Path,
) -> ValidatedBundleForAssembly:
    if bundle_slot not in _BUNDLE_SLOT_ORDER:
        raise ValueError(f"unsupported_bundle_slot:{bundle_slot}")
    if not bundle_root.exists():
        raise FileNotFoundError(f"bundle_root_missing:{bundle_slot}:{bundle_root}")
    bundle_result = validate_bundle_root(bundle_root)
    if not bundle_result.valid:
        raise ValueError(
            f"bundle_validation_failed:{bundle_slot}:{bundle_result.validation_result}:{bundle_result.failure_reason or 'unknown'}"
        )
    expected_bundle_kind = _SLOT_BUNDLE_KIND[bundle_slot]
    if bundle_result.bundle_kind != expected_bundle_kind:
        raise ValueError(
            f"bundle_kind_mismatch:{bundle_slot}:{bundle_result.bundle_kind or 'missing'}:{expected_bundle_kind}"
        )
    bundle_contract = get_bundle_contract(
        str(bundle_result.bundle_contract_id),
        str(bundle_result.bundle_contract_version),
    )
    provenance_payload = _load_provenance_payload(bundle_root)
    _validate_required_bundle_outputs(bundle_root=bundle_root, bundle_contract=bundle_contract)
    return ValidatedBundleForAssembly(
        bundle_slot=bundle_slot,
        bundle_root=bundle_root,
        bundle_result=bundle_result,
        bundle_contract=bundle_contract,
        provenance_payload=provenance_payload,
    )


def _stable_relative_path(output_root: Path, bundle_root: Path) -> str:
    return os.path.relpath(bundle_root, output_root).replace(os.sep, "/")


def _bundle_manifest_entry(
    *,
    output_root: Path,
    bundle: ValidatedBundleForAssembly,
) -> dict[str, Any]:
    payload = {
        "bundle_slot": bundle.bundle_slot,
        "required": True,
        "relative_path": _stable_relative_path(output_root, bundle.bundle_root),
        "bundle_contract_id": bundle.bundle_result.bundle_contract_id,
        "bundle_contract_version": bundle.bundle_result.bundle_contract_version,
        "bundle_kind": bundle.bundle_result.bundle_kind,
        "producer_id": bundle.bundle_result.producer_id,
        "producer_version": bundle.bundle_result.producer_version,
        "run_id": bundle.bundle_result.run_id,
        "source_revision_state": bundle.bundle_result.source_revision_state,
        "provenance_sidecar_filename": bundle.bundle_contract.provenance_sidecar_filename,
    }
    fingerprint = bundle.provenance_payload.get("parameter_fingerprint_sha256")
    if isinstance(fingerprint, str):
        payload["parameter_fingerprint_sha256"] = fingerprint
    return payload


def _bundle_lineage_entry(
    *,
    output_root: Path,
    bundle: ValidatedBundleForAssembly,
) -> dict[str, Any]:
    source_context = bundle.provenance_payload.get("source_context") or {}
    payload = {
        "bundle_slot": bundle.bundle_slot,
        "relative_path": _stable_relative_path(output_root, bundle.bundle_root),
        "bundle_contract_id": bundle.bundle_result.bundle_contract_id,
        "bundle_contract_version": bundle.bundle_result.bundle_contract_version,
        "bundle_kind": bundle.bundle_result.bundle_kind,
        "producer_id": bundle.bundle_result.producer_id,
        "producer_version": bundle.bundle_result.producer_version,
        "run_id": bundle.bundle_result.run_id,
        "source_revision_state": bundle.bundle_result.source_revision_state,
        "source_revision": source_context.get("source_revision"),
        "provenance_sidecar_filename": bundle.bundle_contract.provenance_sidecar_filename,
        "bundle_provenance_sha256": file_sha256(bundle.bundle_root / ARTIFACT_BUNDLE_PROVENANCE_FILENAME),
    }
    fingerprint = bundle.provenance_payload.get("parameter_fingerprint_sha256")
    if isinstance(fingerprint, str):
        payload["parameter_fingerprint_sha256"] = fingerprint
    return payload


def _ensure_source_revision_consistency(bundles: tuple[ValidatedBundleForAssembly, ...]) -> None:
    available_revisions = {
        str((bundle.provenance_payload.get("source_context") or {}).get("source_revision"))
        for bundle in bundles
        if (bundle.provenance_payload.get("source_context") or {}).get("source_revision_state") == "available"
        and (bundle.provenance_payload.get("source_context") or {}).get("source_revision") not in (None, "")
    }
    if len(available_revisions) > 1:
        raise ValueError(
            "inconsistent_source_revision_available:" + ",".join(sorted(available_revisions))
        )


def _source_revision_coherence_state(bundles: tuple[ValidatedBundleForAssembly, ...]) -> str:
    has_available = False
    has_unavailable = False
    revisions: set[str] = set()
    for bundle in bundles:
        source_context = bundle.provenance_payload.get("source_context") or {}
        state = source_context.get("source_revision_state")
        if state == "available":
            has_available = True
            revision = source_context.get("source_revision")
            if isinstance(revision, str) and revision:
                revisions.add(revision)
        elif state == "unavailable":
            has_unavailable = True
    if has_available and has_unavailable:
        return "mixed_available_unavailable"
    if has_available:
        return "coherent" if len(revisions) <= 1 else "incoherent"
    return "all_unavailable"


def _run_family_id(
    *,
    collection_manifest_sha256: str,
    lineage_entries: list[dict[str, Any]],
) -> str:
    encoded = json.dumps(
        {
            "collection_manifest_sha256": collection_manifest_sha256,
            "bundles": lineage_entries,
        },
        ensure_ascii=False,
        separators=(",", ":"),
        sort_keys=True,
    ).encode("utf-8")
    return _sha256_bytes(encoded)


def _build_manifest_payload(
    *,
    output_root: Path,
    bundles: tuple[ValidatedBundleForAssembly, ...],
    assembled_at_utc: str,
) -> dict[str, Any]:
    contract = get_collection_contract()
    contract_ref = get_collection_contract_reference()
    bundle_entries = [
        _bundle_manifest_entry(output_root=output_root, bundle=bundle)
        for bundle in bundles
    ]
    payload = {
        "schema_id": contract_ref.schema_id,
        "schema_version": contract_ref.schema_version,
        "collection_contract_id": contract_ref.collection_contract_id,
        "collection_contract_version": contract_ref.collection_contract_version,
        "collection_kind": contract_ref.collection_kind,
        "assembled_at_utc": assembled_at_utc,
        "assembler_id": ASSEMBLER_ID,
        "assembler_version": producer_version(),
        "layout_mode": "aggregated_bundle_collection",
        "bundles": bundle_entries,
        "allow_legacy_flat_fallback": AGGREGATED_COLLECTION_ALLOW_LEGACY_FLAT_FALLBACK,
    }
    validator = Draft7Validator(contract.schema)
    errors = sorted(
        validator.iter_errors(payload),
        key=lambda item: (list(item.absolute_path), item.message),
    )
    if errors:
        first = errors[0]
        location = ".".join(str(part) for part in first.absolute_path) or "$"
        raise ValueError(f"collection_manifest_schema_invalid:{location}:{first.message}")
    return payload


def _build_lineage_payload(
    *,
    output_root: Path,
    bundles: tuple[ValidatedBundleForAssembly, ...],
    assembled_at_utc: str,
    collection_manifest_sha256: str,
    collection_contract_ref: CollectionContractReference,
) -> dict[str, Any]:
    contract = get_lineage_contract()
    contract_ref = get_lineage_contract_reference()
    lineage_entries = [
        _bundle_lineage_entry(output_root=output_root, bundle=bundle)
        for bundle in bundles
    ]
    source_revision_state = _source_revision_coherence_state(bundles)
    payload = {
        "schema_id": contract_ref.schema_id,
        "schema_version": contract_ref.schema_version,
        "lineage_contract_id": contract_ref.lineage_contract_id,
        "lineage_contract_version": contract_ref.lineage_contract_version,
        "collection_contract_id": collection_contract_ref.collection_contract_id,
        "collection_contract_version": collection_contract_ref.collection_contract_version,
        "collection_manifest_sha256": collection_manifest_sha256,
        "lineage_mode": LINEAGE_MODE,
        "assembled_at_utc": assembled_at_utc,
        "assembler_id": ASSEMBLER_ID,
        "assembler_version": producer_version(),
        "run_family_id": _run_family_id(
            collection_manifest_sha256=collection_manifest_sha256,
            lineage_entries=lineage_entries,
        ),
        "bundles": lineage_entries,
        "coherence_assertions": {
            "source_revision_coherence_state": source_revision_state,
            "bundle_slot_uniqueness_state": "unique",
            "producer_compatibility_state": "validated_by_bundle_contracts",
            "collection_binding_state": "collection_manifest_sha256_bound",
            "lineage_validation_mode": LINEAGE_MODE,
        },
    }
    validator = Draft7Validator(contract.schema)
    errors = sorted(
        validator.iter_errors(payload),
        key=lambda item: (list(item.absolute_path), item.message),
    )
    if errors:
        first = errors[0]
        location = ".".join(str(part) for part in first.absolute_path) or "$"
        raise ValueError(f"lineage_manifest_schema_invalid:{location}:{first.message}")
    return payload


def assemble_paper2_acceptance_input(
    *,
    analysis_bundle: str | Path,
    ranking_bundle: str | Path,
    synthetic_recovery_bundle: str | Path,
    output_root: str | Path,
    force_overwrite: bool = False,
    dry_run: bool = False,
) -> AcceptanceInputAssemblyResult:
    output_root_path = Path(output_root)
    manifest_path = output_root_path / PAPER2_ACCEPTANCE_INPUT_MANIFEST_FILENAME
    lineage_manifest_path = output_root_path / PAPER2_ACCEPTANCE_LINEAGE_MANIFEST_FILENAME
    if (manifest_path.exists() or lineage_manifest_path.exists()) and not force_overwrite:
        existing_path = manifest_path if manifest_path.exists() else lineage_manifest_path
        raise FileExistsError(f"existing_manifest_requires_force_overwrite:{existing_path}")

    bundles = tuple(
        _validate_bundle_for_assembly(bundle_slot=slot, bundle_root=Path(root))
        for slot, root in (
            ("analysis_bundle", analysis_bundle),
            ("ranking_bundle", ranking_bundle),
            ("synthetic_recovery_bundle", synthetic_recovery_bundle),
        )
    )
    _ensure_source_revision_consistency(bundles)
    collection_contract_ref = get_collection_contract_reference()
    assembled_at_utc = _utc_now()
    manifest_payload = _build_manifest_payload(
        output_root=output_root_path,
        bundles=bundles,
        assembled_at_utc=assembled_at_utc,
    )
    manifest_bytes = _canonical_json_bytes(manifest_payload)
    collection_manifest_sha256 = _sha256_bytes(manifest_bytes)
    lineage_manifest_payload = _build_lineage_payload(
        output_root=output_root_path,
        bundles=bundles,
        assembled_at_utc=assembled_at_utc,
        collection_manifest_sha256=collection_manifest_sha256,
        collection_contract_ref=collection_contract_ref,
    )
    if dry_run:
        return AcceptanceInputAssemblyResult(
            output_root=output_root_path,
            manifest_path=manifest_path,
            manifest_payload=manifest_payload,
            lineage_manifest_path=lineage_manifest_path,
            lineage_manifest_payload=lineage_manifest_payload,
            dry_run=True,
        )

    output_root_path.mkdir(parents=True, exist_ok=True)
    temp_path = manifest_path.with_suffix(".json.tmp")
    temp_path.write_bytes(manifest_bytes)
    temp_path.replace(manifest_path)
    lineage_temp_path = lineage_manifest_path.with_suffix(".json.tmp")
    lineage_temp_path.write_bytes(_canonical_json_bytes(lineage_manifest_payload))
    lineage_temp_path.replace(lineage_manifest_path)
    return AcceptanceInputAssemblyResult(
        output_root=output_root_path,
        manifest_path=manifest_path,
        manifest_payload=manifest_payload,
        lineage_manifest_path=lineage_manifest_path,
        lineage_manifest_payload=lineage_manifest_payload,
        dry_run=False,
    )
