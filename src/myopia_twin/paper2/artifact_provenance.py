from __future__ import annotations

from datetime import datetime, timezone
from hashlib import sha256
from importlib.metadata import PackageNotFoundError, version as package_version
import json
from pathlib import Path
import subprocess
from typing import Any

from myopia_twin.paper2.artifact_contracts import (
    ARTIFACT_BUNDLE_PROVENANCE_FILENAME,
    get_artifact_schema_reference,
    get_bundle_contract_reference_by_kind,
)

PROVENANCE_CONTRACT_VERSION = "paper2-artifact-bundle-provenance-v1"


def _utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def file_sha256(path: Path) -> str:
    digest = sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def parameter_fingerprint_sha256(parameter_payload: dict[str, Any]) -> str:
    encoded = json.dumps(parameter_payload, ensure_ascii=False, separators=(",", ":"), sort_keys=True).encode("utf-8")
    return sha256(encoded).hexdigest()


def producer_version() -> str:
    try:
        return package_version("myopia-digital-twin")
    except PackageNotFoundError:
        return "unknown"


def detect_source_context(source_root: Path | None = None) -> dict[str, object]:
    root = Path(source_root or Path.cwd())
    try:
        completed = subprocess.run(
            ["git", "-C", str(root), "rev-parse", "HEAD"],
            capture_output=True,
            check=False,
            text=True,
        )
    except FileNotFoundError:
        return {
            "vcs_type": "git",
            "source_revision": None,
            "source_revision_state": "unavailable",
        }
    if completed.returncode != 0:
        return {
            "vcs_type": "git",
            "source_revision": None,
            "source_revision_state": "unavailable",
        }
    return {
        "vcs_type": "git",
        "source_revision": completed.stdout.strip(),
        "source_revision_state": "available",
    }


def make_input_artifact(
    *,
    artifact_kind: str,
    role: str,
    required: bool,
    logical_id: str,
    relative_path: str | None = None,
    sha256_hex: str | None = None,
) -> dict[str, object]:
    payload: dict[str, object] = {
        "artifact_kind": artifact_kind,
        "role": role,
        "required": required,
        "logical_id": logical_id,
    }
    if relative_path is not None:
        payload["relative_path"] = relative_path
    if sha256_hex is not None:
        payload["sha256"] = sha256_hex
    return payload


def make_upstream_manifest(
    *,
    artifact_kind: str,
    logical_id: str,
    contract_version: str | None = None,
    relative_path: str | None = None,
) -> dict[str, object]:
    payload: dict[str, object] = {
        "artifact_kind": artifact_kind,
        "logical_id": logical_id,
    }
    if contract_version is not None:
        payload["contract_version"] = contract_version
    if relative_path is not None:
        payload["relative_path"] = relative_path
    return payload


def _output_descriptor(output_root: Path, artifact_kind: str, relative_path: str) -> dict[str, object]:
    schema_ref = get_artifact_schema_reference(artifact_kind)
    artifact_path = output_root / relative_path
    return {
        "artifact_kind": artifact_kind,
        "relative_path": relative_path,
        "sha256": file_sha256(artifact_path),
        "schema_id": schema_ref.schema_id,
        "schema_version": schema_ref.schema_version,
    }


def build_artifact_bundle_provenance(
    *,
    bundle_kind: str,
    producer_id: str,
    entrypoint: str,
    argv: list[str],
    output_root: Path,
    parameter_payload: dict[str, Any],
    input_artifacts: list[dict[str, object]],
    output_artifact_specs: list[tuple[str, str]],
    upstream_manifests: list[dict[str, object]],
    source_root: Path | None = None,
    generated_at_utc: str | None = None,
    completed_at_utc: str | None = None,
) -> dict[str, object]:
    generated = generated_at_utc or _utc_now()
    completed = completed_at_utc or _utc_now()
    fingerprint = parameter_fingerprint_sha256(parameter_payload)
    bundle_contract_ref = get_bundle_contract_reference_by_kind(bundle_kind)
    run_seed = json.dumps(
        {
            "bundle_kind": bundle_kind,
            "bundle_contract_id": bundle_contract_ref.bundle_contract_id,
            "entrypoint": entrypoint,
            "generated_at_utc": generated,
            "parameter_fingerprint_sha256": fingerprint,
            "producer_id": producer_id,
        },
        ensure_ascii=False,
        separators=(",", ":"),
        sort_keys=True,
    ).encode("utf-8")
    run_id = sha256(run_seed).hexdigest()
    output_root = Path(output_root)
    output_artifacts = [
        _output_descriptor(output_root, artifact_kind=artifact_kind, relative_path=relative_path)
        for artifact_kind, relative_path in output_artifact_specs
    ]
    return {
        "schema_id": "paper2.artifact_bundle_provenance.schema",
        "schema_version": "1.0.0",
        "provenance_contract_version": PROVENANCE_CONTRACT_VERSION,
        "bundle_kind": bundle_kind,
        "bundle_contract_id": bundle_contract_ref.bundle_contract_id,
        "bundle_contract_version": bundle_contract_ref.bundle_contract_version,
        "producer_id": producer_id,
        "producer_version": producer_version(),
        "run_id": run_id,
        "generated_at_utc": generated,
        "completed_at_utc": completed,
        "entrypoint": entrypoint,
        "argv": list(argv),
        "output_root_relative": ".",
        "source_context": detect_source_context(source_root),
        "parameter_fingerprint_sha256": fingerprint,
        "input_artifacts": input_artifacts,
        "output_artifacts": output_artifacts,
        "upstream_manifests": upstream_manifests,
    }


def write_artifact_bundle_provenance(
    *,
    bundle_kind: str,
    producer_id: str,
    entrypoint: str,
    argv: list[str],
    output_root: Path,
    parameter_payload: dict[str, Any],
    input_artifacts: list[dict[str, object]],
    output_artifact_specs: list[tuple[str, str]],
    upstream_manifests: list[dict[str, object]],
    source_root: Path | None = None,
    generated_at_utc: str | None = None,
    completed_at_utc: str | None = None,
) -> Path:
    payload = build_artifact_bundle_provenance(
        bundle_kind=bundle_kind,
        producer_id=producer_id,
        entrypoint=entrypoint,
        argv=argv,
        output_root=output_root,
        parameter_payload=parameter_payload,
        input_artifacts=input_artifacts,
        output_artifact_specs=output_artifact_specs,
        upstream_manifests=upstream_manifests,
        source_root=source_root,
        generated_at_utc=generated_at_utc,
        completed_at_utc=completed_at_utc,
    )
    provenance_path = Path(output_root) / ARTIFACT_BUNDLE_PROVENANCE_FILENAME
    provenance_path.write_text(
        json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    return provenance_path
