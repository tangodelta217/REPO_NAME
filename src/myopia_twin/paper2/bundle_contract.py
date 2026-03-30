from __future__ import annotations

from functools import lru_cache
import json
from pathlib import Path
from typing import Any

from jsonschema import Draft7Validator

from myopia_twin.paper2.artifact_provenance import file_sha256

PAPER2_RELEASE_BUNDLE_CONTRACT_VERSION = "paper2-release-bundle-v1"
PAPER2_BUNDLE_ARTIFACT_CONTRACT_VERSION = "paper2-release-bundle-artifact-v1"

_REPO_ROOT = Path(__file__).resolve().parents[3]
PAPER2_BUNDLE_MANIFEST_SCHEMA_PATH = _REPO_ROOT / "data" / "schemas" / "paper2_bundle_manifest.schema.json"
PAPER2_RELEASE_BUNDLE_SCHEMA_PATH = _REPO_ROOT / "data" / "schemas" / "paper2_release_bundle.schema.json"

EXPECTED_BUNDLE_NAMES = ("stress_test_bundle", "happy_path_demo_bundle")
EXPECTED_COHORT_TYPES = ("stress_test", "happy_path_demo")


def _load_json(path: Path) -> dict[str, Any]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError(f"schema_invalid:not_object:{path.name}")
    return payload


@lru_cache(maxsize=1)
def load_paper2_bundle_manifest_schema() -> dict[str, Any]:
    return _load_json(PAPER2_BUNDLE_MANIFEST_SCHEMA_PATH)


@lru_cache(maxsize=1)
def load_paper2_release_bundle_schema() -> dict[str, Any]:
    return _load_json(PAPER2_RELEASE_BUNDLE_SCHEMA_PATH)


def _validate_schema_payload(*, payload: dict[str, Any], schema: dict[str, Any], error_prefix: str) -> None:
    validator = Draft7Validator(schema)
    errors = sorted(validator.iter_errors(payload), key=lambda item: (list(item.absolute_path), item.message))
    if errors:
        first = errors[0]
        location = ".".join(str(part) for part in first.absolute_path) or "$"
        raise ValueError(f"{error_prefix}:{location}:{first.message}")


def validate_paper2_bundle_manifest_payload(payload: dict[str, Any]) -> None:
    _validate_schema_payload(
        payload=payload,
        schema=load_paper2_bundle_manifest_schema(),
        error_prefix="paper2_bundle_manifest_schema_invalid",
    )


def validate_paper2_release_bundle_payload(payload: dict[str, Any]) -> None:
    _validate_schema_payload(
        payload=payload,
        schema=load_paper2_release_bundle_schema(),
        error_prefix="paper2_release_bundle_schema_invalid",
    )
    bundle_names = tuple(item["bundle_name"] for item in payload["bundles"])
    if tuple(sorted(bundle_names)) != tuple(sorted(EXPECTED_BUNDLE_NAMES)):
        raise ValueError("paper2_release_bundle_invalid:bundle_name_set")
    cohort_types = tuple(item["cohort_type"] for item in payload["bundles"])
    if tuple(sorted(cohort_types)) != tuple(sorted(EXPECTED_COHORT_TYPES)):
        raise ValueError("paper2_release_bundle_invalid:cohort_type_set")


def validate_release_bundle_directory(
    output_dir: str | Path,
    *,
    manifest_filename: str,
    artifact_manifest_filename: str,
    checksums_filename: str,
) -> dict[str, Any]:
    root = Path(output_dir)
    manifest_path = root / manifest_filename
    payload = _load_json(manifest_path)
    validate_paper2_release_bundle_payload(payload)
    if not (root / payload["summary_markdown"]).exists():
        raise ValueError("paper2_release_bundle_invalid:summary_missing")
    if payload["checksums_filename"] != checksums_filename:
        raise ValueError("paper2_release_bundle_invalid:checksums_filename")
    checksums_path = root / checksums_filename
    if not checksums_path.exists():
        raise ValueError("paper2_release_bundle_invalid:checksums_missing")
    checksum_lines = checksums_path.read_text(encoding="utf-8").splitlines()
    if len(checksum_lines) != int(payload["checksums_entry_count"]):
        raise ValueError("paper2_release_bundle_invalid:checksums_entry_count")
    for bundle in payload["bundles"]:
        manifest_path = root / bundle["manifest_path"]
        if manifest_path.name != artifact_manifest_filename:
            raise ValueError("paper2_release_bundle_invalid:artifact_manifest_name")
        if not manifest_path.exists():
            raise ValueError("paper2_release_bundle_invalid:artifact_manifest_missing")
        if file_sha256(manifest_path) != bundle["manifest_sha256"]:
            raise ValueError("paper2_release_bundle_invalid:artifact_manifest_sha256")
        artifact_payload = _load_json(manifest_path)
        validate_paper2_bundle_manifest_payload(artifact_payload)
    return payload
