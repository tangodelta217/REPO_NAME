from __future__ import annotations

import csv
from dataclasses import dataclass
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import shutil
import tempfile
from typing import Any

from jsonschema import Draft7Validator

from myopia_twin.governance.prior_traceability import load_frozen_population_provenance
from myopia_twin.governance.release_gates import paper2_release_requirements
from myopia_twin.governance.release_gates import load_release_gate_registry
from myopia_twin.paper2.acceptance_input_assembler import (
    PAPER2_ACCEPTANCE_INPUT_MANIFEST_FILENAME,
    PAPER2_ACCEPTANCE_LINEAGE_MANIFEST_FILENAME,
)
from myopia_twin.paper2.artifact_contracts import (
    ARTIFACT_BUNDLE_PROVENANCE_FILENAME,
    AcceptanceArtifactBundle,
    BundleContract,
    BundleContractResult,
    get_artifact_schema_reference,
    get_bundle_contract,
    get_bundle_registry,
    get_collection_contract_reference,
    get_lineage_contract_reference,
    get_provenance_contract,
    validate_acceptance_snapshot_artifacts,
)
from myopia_twin.paper2.artifact_provenance import file_sha256, producer_version
from myopia_twin.paper2.release_bundle import MODEL_VERSION

PAPER2_ACCEPTANCE_SNAPSHOT_FILENAME = "paper2_acceptance_snapshot.json"
PAPER2_ACCEPTANCE_TABLE_FILENAME = "paper2_acceptance_table.csv"
PAPER2_THRESHOLD_NOTE_FILENAME = "paper2_threshold_note.md"
PAPER2_RELEASE_MANIFEST_FILENAME = "paper2_release_manifest.json"
PAPER2_RELEASE_CHECKSUMS_FILENAME = "paper2_release_checksums_sha256.txt"
RELEASE_SCHEMA_RELATIVE_PATH = Path("schemas/releases/paper2_release.schema.json")
RELEASE_CONTRACT_ID = "paper2.release.v1"
RELEASE_CONTRACT_VERSION = "paper2-release-v1"
RELEASE_KIND = "paper2_governance_release"
RELEASE_VALIDATION_MODE = "validated_collection_root_with_existing_governance_outputs_v1"
RELEASER_ID = "myopia_twin.cli.freeze_paper2_release"
_BUNDLE_SLOT_ORDER = (
    "analysis_bundle",
    "ranking_bundle",
    "synthetic_recovery_bundle",
)
SURFACE_CONFORMANCE_SUMMARY_VERSION = "paper2-release-surface-conformance-summary-v1"


def _paper2_gate_config() -> dict[str, Any]:
    return paper2_release_requirements()


@dataclass(frozen=True)
class SchemaInventoryEntry:
    schema_role: str
    schema_id: str
    schema_version: str
    source_path: Path
    relative_path: str


@dataclass(frozen=True)
class IncludedArtifact:
    artifact_role: str
    relative_path: str
    artifact_kind: str
    required: bool
    schema_id: str | None = None
    schema_version: str | None = None


@dataclass(frozen=True)
class ValidatedCollectionReleaseSource:
    collection_root: Path
    bundle_roots: dict[str, Path]
    artifacts: AcceptanceArtifactBundle
    snapshot_path: Path
    snapshot_payload: dict[str, Any]
    acceptance_table_path: Path
    threshold_note_path: Path
    threshold_note_text: str


@dataclass(frozen=True)
class Paper2ReleaseBuildResult:
    collection_root: Path
    output_release_dir: Path
    release_manifest_path: Path
    release_manifest_payload: dict[str, Any]
    checksum_manifest_path: Path
    checksum_lines: tuple[str, ...]
    dry_run: bool


def _utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _canonical_json_bytes(payload: dict[str, Any]) -> bytes:
    return (json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8")


def _canonical_hash_payload(payload: dict[str, Any]) -> bytes:
    return json.dumps(payload, ensure_ascii=False, separators=(",", ":"), sort_keys=True).encode("utf-8")


def _sha256_bytes(data: bytes) -> str:
    return sha256(data).hexdigest()


def _write_json(path: Path, payload: dict[str, Any]) -> None:
    path.write_bytes(_canonical_json_bytes(payload))


def _load_release_schema() -> dict[str, Any]:
    schema_path = Path(__file__).resolve().parent / RELEASE_SCHEMA_RELATIVE_PATH
    payload = json.loads(schema_path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError("release_schema_invalid:not_object")
    return payload


def _validate_release_manifest_schema(payload: dict[str, Any]) -> None:
    schema = _load_release_schema()
    validator = Draft7Validator(schema)
    errors = sorted(validator.iter_errors(payload), key=lambda item: (list(item.absolute_path), item.message))
    if errors:
        first = errors[0]
        location = ".".join(str(part) for part in first.absolute_path) or "$"
        raise ValueError(f"release_manifest_schema_invalid:{location}:{first.message}")


def _bundle_roots_from_collection_manifest(collection_root: Path) -> dict[str, Path]:
    manifest_path = collection_root / PAPER2_ACCEPTANCE_INPUT_MANIFEST_FILENAME
    if not manifest_path.exists():
        raise FileNotFoundError(f"collection_manifest_missing:{manifest_path}")
    payload = json.loads(manifest_path.read_text(encoding="utf-8"))
    bundles = payload.get("bundles")
    if not isinstance(bundles, list):
        raise ValueError("collection_manifest_invalid:bundles_not_list")
    roots: dict[str, Path] = {}
    for item in bundles:
        if not isinstance(item, dict):
            raise ValueError("collection_manifest_invalid:bundle_entry_not_object")
        slot = item.get("bundle_slot")
        relative_path = item.get("relative_path")
        if not isinstance(slot, str) or slot not in _BUNDLE_SLOT_ORDER:
            raise ValueError("collection_manifest_invalid:unsupported_bundle_slot")
        if not isinstance(relative_path, str):
            raise ValueError(f"collection_manifest_invalid:relative_path_missing:{slot}")
        roots[slot] = collection_root / relative_path
    missing = [slot for slot in _BUNDLE_SLOT_ORDER if slot not in roots]
    if missing:
        raise ValueError(f"collection_manifest_invalid:missing_bundle_slots:{','.join(missing)}")
    return roots


def _validate_governance_snapshot(snapshot_path: Path) -> dict[str, Any]:
    gate = _paper2_gate_config()
    if not snapshot_path.exists():
        raise FileNotFoundError(f"acceptance_snapshot_missing:{snapshot_path}")
    payload = json.loads(snapshot_path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError("acceptance_snapshot_invalid:not_object")
    if payload.get("contract_version") != gate["required_acceptance_snapshot_contract_version"]:
        raise ValueError("acceptance_snapshot_invalid:contract_version")
    if payload.get("warning") != gate["required_warning"]:
        raise ValueError("acceptance_snapshot_invalid:warning")
    rows = payload.get("rows")
    if not isinstance(rows, list):
        raise ValueError("acceptance_snapshot_invalid:rows_not_list")
    return payload


def _validate_acceptance_table(path: Path, expected_rows: int) -> None:
    if not path.exists():
        raise FileNotFoundError(f"acceptance_table_missing:{path}")
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        fieldnames = tuple(reader.fieldnames or ())
        if not fieldnames:
            raise ValueError("acceptance_table_invalid:missing_header")
        rows = list(reader)
    if len(rows) != expected_rows:
        raise ValueError("acceptance_table_invalid:row_count_mismatch")


def _validate_threshold_note(path: Path) -> str:
    gate = _paper2_gate_config()
    if not path.exists():
        raise FileNotFoundError(f"threshold_note_missing:{path}")
    text = path.read_text(encoding="utf-8")
    if "# Paper 2 Threshold Candidate Note" not in text:
        raise ValueError("threshold_note_invalid:missing_title")
    if gate["required_warning"] not in text:
        raise ValueError("threshold_note_invalid:missing_research_warning")
    return text


def _int_value(value: object) -> int:
    if value in (None, ""):
        return 0
    return int(value)


def _snapshot_evidence_state_counts(snapshot_payload: dict[str, Any]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for row in snapshot_payload.get("rows", []):
        if not isinstance(row, dict):
            continue
        state = str(row.get("evidence_state") or "missing")
        counts[state] = counts.get(state, 0) + 1
    return dict(sorted(counts.items()))


def _governance_support_summary(snapshot_payload: dict[str, Any]) -> dict[str, object]:
    status_counts = dict(snapshot_payload.get("status_counts", {}))
    evidence_state_counts = _snapshot_evidence_state_counts(snapshot_payload)
    return {
        "snapshot_status_counts": status_counts,
        "evidence_state_counts": evidence_state_counts,
        "candidate_only_pending_governance_count": int(status_counts.get("candidate_only_pending_governance", 0)),
        "blocked_status_count": sum(count for status, count in status_counts.items() if str(status).startswith("blocked_")),
    }


def _governance_abstention_summary(validated: "ValidatedCollectionReleaseSource") -> dict[str, object]:
    rows = validated.artifacts.ranking_stability_table.rows
    total_windows = sum(_int_value(row.get("replay_window_count")) for row in rows)
    evaluable_windows = sum(_int_value(row.get("evaluable_window_count")) for row in rows)
    blocked_windows = sum(_int_value(row.get("blocked_window_count")) for row in rows)
    robust_gray_zone_windows = sum(_int_value(row.get("robust_gray_zone_window_count")) for row in rows)
    robust_abstain_windows = sum(_int_value(row.get("robust_abstain_window_count")) for row in rows)
    return {
        "ranking_window_count": total_windows,
        "ranking_evaluable_window_count": evaluable_windows,
        "ranking_blocked_window_count": blocked_windows,
        "robust_gray_zone_window_count": robust_gray_zone_windows,
        "robust_abstain_window_count": robust_abstain_windows,
        "robust_gray_zone_rate": None if total_windows == 0 else round(robust_gray_zone_windows / total_windows, 6),
        "robust_abstain_rate": None if total_windows == 0 else round(robust_abstain_windows / total_windows, 6),
    }


def _governance_surface_conformance_summary(
    *,
    validated: "ValidatedCollectionReleaseSource",
    included_artifacts: list[dict[str, Any]],
) -> dict[str, object]:
    prior_manifest = load_frozen_population_provenance()
    release_registry = load_release_gate_registry()
    warning = str(validated.snapshot_payload.get("warning") or "")
    return {
        "summary_contract_version": SURFACE_CONFORMANCE_SUMMARY_VERSION,
        "surface_id": "paper2_governance_release",
        "model_version": MODEL_VERSION,
        "priors_version": prior_manifest.prior_version,
        "release_gate_version": release_registry["contract_version"],
        "provenance_summary": {
            "acceptance_warning": warning,
            "acceptance_warning_present": bool(warning),
            "threshold_note_warning_present": warning in validated.threshold_note_text,
            "included_artifact_count": len(included_artifacts),
            "acceptance_snapshot_contract_version": validated.snapshot_payload.get("contract_version"),
            "release_validation_mode": RELEASE_VALIDATION_MODE,
        },
        "support_summary": _governance_support_summary(validated.snapshot_payload),
        "abstention_summary": _governance_abstention_summary(validated),
        "research_boundary": [
            warning,
            "paper2_governance_release_is_not_clinical_validation",
        ],
    }


def _all_artifact_results(artifacts: AcceptanceArtifactBundle) -> tuple[Any, ...]:
    return (
        artifacts.bootstrap_settings_manifest,
        artifacts.profile_likelihood_settings_manifest,
        artifacts.al_forecast_metrics,
        artifacts.se_forecast_metrics,
        artifacts.low_confidence_summary,
        artifacts.identifiability_summary,
        artifacts.ranking_stability_table,
        artifacts.ranking_block_reasons,
        artifacts.treatment_provenance_manifest,
        artifacts.parameter_recovery_error,
        artifacts.synthetic_recovery_results,
        artifacts.recovery_block_reasons,
        artifacts.replay_design_manifest,
        artifacts.synthetic_truth_manifest,
    )


def _validate_collection_release_source(collection_root: Path) -> ValidatedCollectionReleaseSource:
    gate = _paper2_gate_config()
    bundle_roots = _bundle_roots_from_collection_manifest(collection_root)
    if set(bundle_roots) != set(gate["required_bundle_slots"]):
        raise ValueError("collection_manifest_invalid:bundle_slot_set_mismatch")
    artifacts = validate_acceptance_snapshot_artifacts(
        bootstrap_settings_manifest_path=bundle_roots["analysis_bundle"] / "bootstrap_settings_manifest.json",
        profile_likelihood_settings_manifest_path=bundle_roots["analysis_bundle"] / "profile_likelihood_settings_manifest.json",
        al_forecast_metrics_path=bundle_roots["analysis_bundle"] / "al_forecast_metrics.csv",
        se_forecast_metrics_path=bundle_roots["analysis_bundle"] / "se_forecast_metrics.csv",
        low_confidence_summary_path=bundle_roots["analysis_bundle"] / "low_confidence_summary.csv",
        identifiability_summary_path=bundle_roots["analysis_bundle"] / "identifiability_summary.csv",
        ranking_stability_table_path=bundle_roots["ranking_bundle"] / "ranking_stability_table.csv",
        ranking_block_reasons_path=bundle_roots["ranking_bundle"] / "ranking_block_reasons.csv",
        treatment_provenance_manifest_path=bundle_roots["ranking_bundle"] / "treatment_provenance_manifest.json",
        parameter_recovery_error_path=bundle_roots["synthetic_recovery_bundle"] / "parameter_recovery_error.csv",
        synthetic_recovery_results_path=bundle_roots["synthetic_recovery_bundle"] / "synthetic_recovery_results.csv",
        recovery_block_reasons_path=bundle_roots["synthetic_recovery_bundle"] / "recovery_block_reasons.csv",
        replay_design_manifest_path=bundle_roots["synthetic_recovery_bundle"] / "replay_design_manifest.json",
        synthetic_truth_manifest_path=bundle_roots["synthetic_recovery_bundle"] / "synthetic_truth_manifest.json",
    )
    if not artifacts.collection.valid:
        raise ValueError(
            f"collection_validation_failed:{artifacts.collection.validation_result}:{artifacts.collection.failure_reason or 'unknown'}"
        )
    if (
        not gate["legacy_flat_fallback_release_eligible"]
        and artifacts.collection.layout_mode == "legacy_flat_fallback"
    ):
        raise ValueError("collection_validation_failed:legacy_flat_fallback_release_blocked")
    if not artifacts.lineage.valid:
        raise ValueError(
            f"lineage_validation_failed:{artifacts.lineage.validation_result}:{artifacts.lineage.failure_reason or 'unknown'}"
        )
    for bundle_result in (artifacts.analysis_bundle, artifacts.ranking_bundle, artifacts.synthetic_recovery_bundle):
        if not bundle_result.valid:
            raise ValueError(
                f"bundle_validation_failed:{bundle_result.bundle_kind or 'missing'}:{bundle_result.validation_result}:{bundle_result.failure_reason or 'unknown'}"
            )
    for result in _all_artifact_results(artifacts):
        if result.validation_state not in {"valid", "not_run"}:
            raise ValueError(
                f"artifact_validation_failed:{result.artifact_kind}:{result.validation_state}:{result.validation_result}"
            )
    snapshot_path = collection_root / PAPER2_ACCEPTANCE_SNAPSHOT_FILENAME
    snapshot_payload = _validate_governance_snapshot(snapshot_path)
    acceptance_table_path = collection_root / PAPER2_ACCEPTANCE_TABLE_FILENAME
    _validate_acceptance_table(acceptance_table_path, expected_rows=len(snapshot_payload["rows"]))
    threshold_note_path = collection_root / PAPER2_THRESHOLD_NOTE_FILENAME
    threshold_note_text = _validate_threshold_note(threshold_note_path)
    return ValidatedCollectionReleaseSource(
        collection_root=collection_root,
        bundle_roots=bundle_roots,
        artifacts=artifacts,
        snapshot_path=snapshot_path,
        snapshot_payload=snapshot_payload,
        acceptance_table_path=acceptance_table_path,
        threshold_note_path=threshold_note_path,
        threshold_note_text=threshold_note_text,
    )


def _copy_file(src: Path, dst: Path) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)


def _bundle_copy_entries(
    *,
    bundle_slot: str,
    bundle_root: Path,
    bundle_contract: BundleContract,
    provenance_payload: dict[str, Any],
) -> list[IncludedArtifact]:
    del bundle_slot
    entries = [
        IncludedArtifact(
            artifact_role="bundle_provenance",
            relative_path=(bundle_root.name + "/" + ARTIFACT_BUNDLE_PROVENANCE_FILENAME),
            artifact_kind="artifact_bundle_provenance",
            required=True,
            schema_id="paper2.artifact_bundle_provenance.schema",
            schema_version="1.0.0",
        )
    ]
    output_artifacts = provenance_payload.get("output_artifacts")
    if not isinstance(output_artifacts, list):
        raise ValueError("bundle_provenance_invalid:output_artifacts_not_list")
    relative_path_to_schema = {
        spec.relative_path: (spec.artifact_kind, spec.expected_schema_id, spec.expected_schema_version)
        for spec in bundle_contract.required_output_artifacts + bundle_contract.optional_output_artifacts
    }
    for item in sorted(output_artifacts, key=lambda entry: str(entry.get("relative_path", ""))):
        if not isinstance(item, dict):
            raise ValueError("bundle_provenance_invalid:output_artifact_not_object")
        relative_path = item.get("relative_path")
        if not isinstance(relative_path, str):
            raise ValueError("bundle_provenance_invalid:relative_path_missing")
        artifact_kind, schema_id, schema_version = relative_path_to_schema.get(
            relative_path,
            (
                str(item.get("artifact_kind") or "bundle_output"),
                str(item.get("schema_id") or ""),
                str(item.get("schema_version") or ""),
            ),
        )
        entries.append(
            IncludedArtifact(
                artifact_role="bundle_output",
                relative_path=bundle_root.name + "/" + relative_path,
                artifact_kind=artifact_kind,
                required=True,
                schema_id=(schema_id or None),
                schema_version=(schema_version or None),
            )
        )
    return entries


def _schema_inventory_sources(validated: ValidatedCollectionReleaseSource) -> list[SchemaInventoryEntry]:
    collection_ref = get_collection_contract_reference()
    lineage_ref = get_lineage_contract_reference()
    provenance_contract = get_provenance_contract()
    bundle_registry = get_bundle_registry()
    release_schema_path = Path(__file__).resolve().parent / RELEASE_SCHEMA_RELATIVE_PATH
    entries: list[SchemaInventoryEntry] = [
        SchemaInventoryEntry(
            schema_role="collection_schema",
            schema_id=collection_ref.schema_id,
            schema_version=collection_ref.schema_version,
            source_path=Path(collection_ref.schema_path),
            relative_path="schemas/collections/" + Path(collection_ref.schema_path).name,
        ),
        SchemaInventoryEntry(
            schema_role="lineage_schema",
            schema_id=lineage_ref.schema_id,
            schema_version=lineage_ref.schema_version,
            source_path=Path(lineage_ref.schema_path),
            relative_path="schemas/collections/" + Path(lineage_ref.schema_path).name,
        ),
        SchemaInventoryEntry(
            schema_role="release_schema",
            schema_id="paper2.release.schema",
            schema_version="1.0.0",
            source_path=release_schema_path,
            relative_path="schemas/releases/" + release_schema_path.name,
        ),
        SchemaInventoryEntry(
            schema_role="bundle_registry_schema",
            schema_id=bundle_registry.schema_id,
            schema_version=bundle_registry.schema_version,
            source_path=Path(bundle_registry.schema_path),
            relative_path="schemas/bundles/" + Path(bundle_registry.schema_path).name,
        ),
        SchemaInventoryEntry(
            schema_role="bundle_registry_document",
            schema_id=bundle_registry.registry_id,
            schema_version=bundle_registry.registry_version,
            source_path=Path(bundle_registry.schema_path).with_name("paper2_bundle_contract_registry.json"),
            relative_path="schemas/bundles/paper2_bundle_contract_registry.json",
        ),
        SchemaInventoryEntry(
            schema_role="provenance_schema",
            schema_id=provenance_contract.schema_id,
            schema_version=provenance_contract.schema_version,
            source_path=Path(provenance_contract.schema_path),
            relative_path="schemas/provenance/" + Path(provenance_contract.schema_path).name,
        ),
    ]
    bundle_contracts: list[BundleContractResult] = [
        validated.artifacts.analysis_bundle,
        validated.artifacts.ranking_bundle,
        validated.artifacts.synthetic_recovery_bundle,
    ]
    seen_bundle_contracts: set[tuple[str, str]] = set()
    for bundle_result in bundle_contracts:
        key = (str(bundle_result.bundle_contract_id), str(bundle_result.bundle_contract_version))
        if key in seen_bundle_contracts:
            continue
        seen_bundle_contracts.add(key)
        contract = get_bundle_contract(*key)
        entries.append(
            SchemaInventoryEntry(
                schema_role=f"bundle_contract:{contract.bundle_kind}",
                schema_id=contract.schema_id,
                schema_version=contract.schema_version,
                source_path=Path(contract.schema_path),
                relative_path="schemas/bundles/" + Path(contract.schema_path).name,
            )
        )
    seen_artifact_schemas: set[tuple[str, str]] = set()
    for bundle_result in bundle_contracts:
        contract = get_bundle_contract(str(bundle_result.bundle_contract_id), str(bundle_result.bundle_contract_version))
        for spec in contract.required_output_artifacts:
            key = (spec.expected_schema_id, spec.expected_schema_version)
            if key in seen_artifact_schemas:
                continue
            seen_artifact_schemas.add(key)
            schema_ref = get_artifact_schema_reference(spec.artifact_kind)
            entries.append(
                SchemaInventoryEntry(
                    schema_role=f"artifact_schema:{spec.artifact_kind}",
                    schema_id=schema_ref.schema_id,
                    schema_version=schema_ref.schema_version,
                    source_path=Path(schema_ref.schema_path),
                    relative_path="schemas/" + Path(schema_ref.schema_path).relative_to(Path(schema_ref.schema_path).parents[1]).as_posix(),
                )
            )
    return sorted(entries, key=lambda item: (item.schema_role, item.relative_path))


def _assert_schema_inventory_complete(entries: list[SchemaInventoryEntry]) -> None:
    required_roles = {
        "collection_schema",
        "lineage_schema",
        "release_schema",
        "bundle_registry_schema",
        "bundle_registry_document",
        "provenance_schema",
        "bundle_contract:paper2_analysis_bundle",
        "bundle_contract:paper2_ranking_bundle",
        "bundle_contract:paper2_synthetic_recovery_bundle",
    }
    missing = sorted(role for role in required_roles if role not in {entry.schema_role for entry in entries})
    if missing:
        raise ValueError(f"schema_inventory_incomplete:{','.join(missing)}")


def _release_copy_plan(validated: ValidatedCollectionReleaseSource) -> list[IncludedArtifact]:
    collection_root = validated.collection_root
    plan = [
        IncludedArtifact(
            artifact_role="collection_manifest",
            relative_path=PAPER2_ACCEPTANCE_INPUT_MANIFEST_FILENAME,
            artifact_kind="paper2_acceptance_input_manifest",
            required=True,
            schema_id=get_collection_contract_reference().schema_id,
            schema_version=get_collection_contract_reference().schema_version,
        ),
        IncludedArtifact(
            artifact_role="lineage_manifest",
            relative_path=PAPER2_ACCEPTANCE_LINEAGE_MANIFEST_FILENAME,
            artifact_kind="paper2_acceptance_lineage_manifest",
            required=True,
            schema_id=get_lineage_contract_reference().schema_id,
            schema_version=get_lineage_contract_reference().schema_version,
        ),
        IncludedArtifact(
            artifact_role="acceptance_snapshot",
            relative_path=PAPER2_ACCEPTANCE_SNAPSHOT_FILENAME,
            artifact_kind="paper2_acceptance_snapshot",
            required=True,
        ),
        IncludedArtifact(
            artifact_role="acceptance_table",
            relative_path=PAPER2_ACCEPTANCE_TABLE_FILENAME,
            artifact_kind="paper2_acceptance_table",
            required=True,
        ),
        IncludedArtifact(
            artifact_role="threshold_note",
            relative_path=PAPER2_THRESHOLD_NOTE_FILENAME,
            artifact_kind="paper2_threshold_note",
            required=True,
        ),
    ]
    for slot in _BUNDLE_SLOT_ORDER:
        bundle_root = validated.bundle_roots[slot]
        provenance_payload = json.loads((bundle_root / ARTIFACT_BUNDLE_PROVENANCE_FILENAME).read_text(encoding="utf-8"))
        bundle_contract = get_bundle_contract(
            str(provenance_payload["bundle_contract_id"]),
            str(provenance_payload["bundle_contract_version"]),
        )
        plan.extend(
            _bundle_copy_entries(
                bundle_slot=slot,
                bundle_root=bundle_root,
                bundle_contract=bundle_contract,
                provenance_payload=provenance_payload,
            )
        )
    return sorted(plan, key=lambda item: (item.relative_path, item.artifact_role))


def _copy_release_artifacts(
    *,
    validated: ValidatedCollectionReleaseSource,
    release_root: Path,
    copy_plan: list[IncludedArtifact],
    schema_entries: list[SchemaInventoryEntry],
) -> list[dict[str, Any]]:
    source_lookup = {
        PAPER2_ACCEPTANCE_INPUT_MANIFEST_FILENAME: validated.collection_root / PAPER2_ACCEPTANCE_INPUT_MANIFEST_FILENAME,
        PAPER2_ACCEPTANCE_LINEAGE_MANIFEST_FILENAME: validated.collection_root / PAPER2_ACCEPTANCE_LINEAGE_MANIFEST_FILENAME,
        PAPER2_ACCEPTANCE_SNAPSHOT_FILENAME: validated.snapshot_path,
        PAPER2_ACCEPTANCE_TABLE_FILENAME: validated.acceptance_table_path,
        PAPER2_THRESHOLD_NOTE_FILENAME: validated.threshold_note_path,
    }
    for slot in _BUNDLE_SLOT_ORDER:
        bundle_root = validated.bundle_roots[slot]
        provenance_path = bundle_root / ARTIFACT_BUNDLE_PROVENANCE_FILENAME
        source_lookup[bundle_root.name + "/" + ARTIFACT_BUNDLE_PROVENANCE_FILENAME] = provenance_path
        provenance_payload = json.loads(provenance_path.read_text(encoding="utf-8"))
        output_artifacts = provenance_payload.get("output_artifacts") or []
        for item in output_artifacts:
            if isinstance(item, dict) and isinstance(item.get("relative_path"), str):
                relative_path = item["relative_path"]
                source_lookup[bundle_root.name + "/" + relative_path] = bundle_root / relative_path

    included: list[dict[str, Any]] = []
    for item in copy_plan:
        source_path = source_lookup.get(item.relative_path)
        if source_path is None or not source_path.exists():
            raise FileNotFoundError(f"required_release_artifact_missing:{item.relative_path}")
        destination_path = release_root / item.relative_path
        _copy_file(source_path, destination_path)
        included.append(
            {
                "artifact_role": item.artifact_role,
                "relative_path": item.relative_path,
                "sha256": file_sha256(destination_path),
                "artifact_kind": item.artifact_kind,
                "required": item.required,
                **({"schema_id": item.schema_id, "schema_version": item.schema_version} if item.schema_id and item.schema_version else {}),
            }
        )

    for entry in schema_entries:
        destination_path = release_root / entry.relative_path
        _copy_file(entry.source_path, destination_path)
        included.append(
            {
                "artifact_role": "schema_inventory_entry",
                "relative_path": entry.relative_path,
                "sha256": file_sha256(destination_path),
                "artifact_kind": "schema_document",
                "required": True,
                "schema_id": entry.schema_id,
                "schema_version": entry.schema_version,
            }
        )
    return sorted(included, key=lambda item: (item["relative_path"], item["artifact_role"]))


def _schema_inventory_payload(release_root: Path, schema_entries: list[SchemaInventoryEntry]) -> list[dict[str, Any]]:
    payload: list[dict[str, Any]] = []
    for entry in schema_entries:
        target = release_root / entry.relative_path
        payload.append(
            {
                "schema_role": entry.schema_role,
                "schema_id": entry.schema_id,
                "schema_version": entry.schema_version,
                "relative_path": entry.relative_path,
                "sha256": file_sha256(target),
            }
        )
    return sorted(payload, key=lambda item: (item["schema_role"], item["relative_path"]))


def _release_id(
    *,
    collection_manifest_sha256: str,
    lineage_manifest_sha256: str,
    included_artifacts: list[dict[str, Any]],
    schema_inventory: list[dict[str, Any]],
) -> str:
    return _sha256_bytes(
        _canonical_hash_payload(
            {
                "collection_manifest_sha256": collection_manifest_sha256,
                "lineage_manifest_sha256": lineage_manifest_sha256,
                "included_artifacts": included_artifacts,
                "schema_inventory": schema_inventory,
            }
        )
    )


def _write_checksums_manifest(release_root: Path) -> tuple[Path, tuple[str, ...]]:
    entries: list[tuple[str, str]] = []
    for path in sorted(item for item in release_root.rglob("*") if item.is_file()):
        relative_path = path.relative_to(release_root).as_posix()
        if relative_path in {PAPER2_RELEASE_CHECKSUMS_FILENAME, PAPER2_RELEASE_MANIFEST_FILENAME}:
            continue
        entries.append((file_sha256(path), relative_path))
    checksum_path = release_root / PAPER2_RELEASE_CHECKSUMS_FILENAME
    lines = tuple(f"{sha}  {relative_path}" for sha, relative_path in entries)
    checksum_path.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")
    return checksum_path, lines


def _revalidate_copied_collection(release_root: Path) -> None:
    bundle_roots = _bundle_roots_from_collection_manifest(release_root)
    artifacts = validate_acceptance_snapshot_artifacts(
        bootstrap_settings_manifest_path=bundle_roots["analysis_bundle"] / "bootstrap_settings_manifest.json",
        profile_likelihood_settings_manifest_path=bundle_roots["analysis_bundle"] / "profile_likelihood_settings_manifest.json",
        al_forecast_metrics_path=bundle_roots["analysis_bundle"] / "al_forecast_metrics.csv",
        se_forecast_metrics_path=bundle_roots["analysis_bundle"] / "se_forecast_metrics.csv",
        low_confidence_summary_path=bundle_roots["analysis_bundle"] / "low_confidence_summary.csv",
        identifiability_summary_path=bundle_roots["analysis_bundle"] / "identifiability_summary.csv",
        ranking_stability_table_path=bundle_roots["ranking_bundle"] / "ranking_stability_table.csv",
        ranking_block_reasons_path=bundle_roots["ranking_bundle"] / "ranking_block_reasons.csv",
        treatment_provenance_manifest_path=bundle_roots["ranking_bundle"] / "treatment_provenance_manifest.json",
        parameter_recovery_error_path=bundle_roots["synthetic_recovery_bundle"] / "parameter_recovery_error.csv",
        synthetic_recovery_results_path=bundle_roots["synthetic_recovery_bundle"] / "synthetic_recovery_results.csv",
        recovery_block_reasons_path=bundle_roots["synthetic_recovery_bundle"] / "recovery_block_reasons.csv",
        replay_design_manifest_path=bundle_roots["synthetic_recovery_bundle"] / "replay_design_manifest.json",
        synthetic_truth_manifest_path=bundle_roots["synthetic_recovery_bundle"] / "synthetic_truth_manifest.json",
    )
    if not artifacts.collection.valid or not artifacts.lineage.valid:
        raise ValueError("copied_release_collection_validation_failed")
    for result in _all_artifact_results(artifacts):
        if result.validation_state not in {"valid", "not_run"}:
            raise ValueError(f"copied_release_artifact_invalid:{result.artifact_kind}:{result.validation_state}")


def _build_release_manifest_payload(
    *,
    validated: ValidatedCollectionReleaseSource,
    release_root: Path,
    included_artifacts: list[dict[str, Any]],
    schema_inventory: list[dict[str, Any]],
    released_at_utc: str,
    checksum_sha256: str,
) -> dict[str, Any]:
    collection_ref = get_collection_contract_reference()
    lineage_ref = get_lineage_contract_reference()
    collection_manifest_sha = file_sha256(release_root / PAPER2_ACCEPTANCE_INPUT_MANIFEST_FILENAME)
    lineage_manifest_sha = file_sha256(release_root / PAPER2_ACCEPTANCE_LINEAGE_MANIFEST_FILENAME)
    payload = {
        "schema_id": "paper2.release.schema",
        "schema_version": "1.0.0",
        "release_contract_id": RELEASE_CONTRACT_ID,
        "release_contract_version": RELEASE_CONTRACT_VERSION,
        "release_kind": RELEASE_KIND,
        "release_id": _release_id(
            collection_manifest_sha256=collection_manifest_sha,
            lineage_manifest_sha256=lineage_manifest_sha,
            included_artifacts=included_artifacts,
            schema_inventory=schema_inventory,
        ),
        "released_at_utc": released_at_utc,
        "releaser_id": RELEASER_ID,
        "releaser_version": producer_version(),
        "collection_contract_id": collection_ref.collection_contract_id,
        "collection_contract_version": collection_ref.collection_contract_version,
        "lineage_contract_id": lineage_ref.lineage_contract_id,
        "lineage_contract_version": lineage_ref.lineage_contract_version,
        "collection_manifest_sha256": collection_manifest_sha,
        "lineage_manifest_sha256": lineage_manifest_sha,
        "included_artifacts": sorted(
            included_artifacts
            + [
                {
                    "artifact_role": "checksum_manifest",
                    "relative_path": PAPER2_RELEASE_CHECKSUMS_FILENAME,
                    "sha256": checksum_sha256,
                    "artifact_kind": "paper2_release_checksums",
                    "required": True,
                }
            ],
            key=lambda item: (item["relative_path"], item["artifact_role"]),
        ),
        "schema_inventory": schema_inventory,
        "checksum_manifest_filename": PAPER2_RELEASE_CHECKSUMS_FILENAME,
        "release_validation_mode": RELEASE_VALIDATION_MODE,
        "surface_conformance_summary": _governance_surface_conformance_summary(
            validated=validated,
            included_artifacts=included_artifacts,
        ),
    }
    _validate_release_manifest_schema(payload)
    return payload


def build_paper2_release(
    *,
    collection_root: str | Path,
    output_release_dir: str | Path,
    force_overwrite: bool = False,
    dry_run: bool = False,
) -> Paper2ReleaseBuildResult:
    collection_root_path = Path(collection_root)
    output_release_dir_path = Path(output_release_dir)
    if output_release_dir_path.exists() and not force_overwrite:
        raise FileExistsError(f"existing_release_requires_force_overwrite:{output_release_dir_path}")

    validated = _validate_collection_release_source(collection_root_path)
    schema_entries = _schema_inventory_sources(validated)
    _assert_schema_inventory_complete(schema_entries)
    copy_plan = _release_copy_plan(validated)
    released_at_utc = _utc_now()

    output_release_dir_path.parent.mkdir(parents=True, exist_ok=True)
    temp_root_path = Path(tempfile.mkdtemp(prefix="paper2_release_", dir=str(output_release_dir_path.parent)))
    try:
        included_artifacts = _copy_release_artifacts(
            validated=validated,
            release_root=temp_root_path,
            copy_plan=copy_plan,
            schema_entries=schema_entries,
        )
        schema_inventory = _schema_inventory_payload(temp_root_path, schema_entries)
        checksum_manifest_path, checksum_lines = _write_checksums_manifest(temp_root_path)
        checksum_sha256 = file_sha256(checksum_manifest_path)
        _revalidate_copied_collection(temp_root_path)
        release_manifest_payload = _build_release_manifest_payload(
            validated=validated,
            release_root=temp_root_path,
            included_artifacts=included_artifacts,
            schema_inventory=schema_inventory,
            released_at_utc=released_at_utc,
            checksum_sha256=checksum_sha256,
        )
        release_manifest_path = temp_root_path / PAPER2_RELEASE_MANIFEST_FILENAME
        _write_json(release_manifest_path, release_manifest_payload)

        if dry_run:
            shutil.rmtree(temp_root_path)
            return Paper2ReleaseBuildResult(
                collection_root=collection_root_path,
                output_release_dir=output_release_dir_path,
                release_manifest_path=output_release_dir_path / PAPER2_RELEASE_MANIFEST_FILENAME,
                release_manifest_payload=release_manifest_payload,
                checksum_manifest_path=output_release_dir_path / PAPER2_RELEASE_CHECKSUMS_FILENAME,
                checksum_lines=checksum_lines,
                dry_run=True,
            )

        if output_release_dir_path.exists():
            shutil.rmtree(output_release_dir_path)
        temp_root_path.replace(output_release_dir_path)
        return Paper2ReleaseBuildResult(
            collection_root=collection_root_path,
            output_release_dir=output_release_dir_path,
            release_manifest_path=output_release_dir_path / PAPER2_RELEASE_MANIFEST_FILENAME,
            release_manifest_payload=release_manifest_payload,
            checksum_manifest_path=output_release_dir_path / PAPER2_RELEASE_CHECKSUMS_FILENAME,
            checksum_lines=checksum_lines,
            dry_run=False,
        )
    except Exception:
        shutil.rmtree(temp_root_path, ignore_errors=True)
        raise
