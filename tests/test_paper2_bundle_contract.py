from __future__ import annotations

import json
from pathlib import Path

import pytest

from myopia_twin.paper2.bundle_contract import (
    validate_paper2_bundle_manifest_payload,
    validate_paper2_release_bundle_payload,
    validate_release_bundle_directory,
)
from myopia_twin.paper2.release_bundle import (
    BUNDLE_ARTIFACT_MANIFEST_FILENAME,
    HAPPY_PATH_DEMO_BUNDLE_NAME,
    PAPER2_RELEASE_BUNDLE_CHECKSUMS_FILENAME,
    PAPER2_RELEASE_BUNDLE_MANIFEST_FILENAME,
    STRESS_TEST_BUNDLE_NAME,
    build_paper2_release_bundle,
)


def test_validate_release_bundle_directory_accepts_both_governed_bundles(tmp_path: Path) -> None:
    result = build_paper2_release_bundle(
        output_dir=tmp_path / "paper2-release-bundle",
        max_patients_per_regime=1,
    )

    payload = validate_release_bundle_directory(
        result.output_dir,
        manifest_filename=PAPER2_RELEASE_BUNDLE_MANIFEST_FILENAME,
        artifact_manifest_filename=BUNDLE_ARTIFACT_MANIFEST_FILENAME,
        checksums_filename=PAPER2_RELEASE_BUNDLE_CHECKSUMS_FILENAME,
    )

    assert {item["bundle_name"] for item in payload["bundles"]} == {
        STRESS_TEST_BUNDLE_NAME,
        HAPPY_PATH_DEMO_BUNDLE_NAME,
    }


def test_release_bundle_contract_rejects_missing_expected_bundle_name(tmp_path: Path) -> None:
    result = build_paper2_release_bundle(
        output_dir=tmp_path / "paper2-release-bundle",
        max_patients_per_regime=1,
    )
    payload = json.loads((result.output_dir / PAPER2_RELEASE_BUNDLE_MANIFEST_FILENAME).read_text(encoding="utf-8"))
    payload["bundles"][1]["bundle_name"] = STRESS_TEST_BUNDLE_NAME
    payload["bundles"][1]["cohort_type"] = "stress_test"

    with pytest.raises(ValueError, match="paper2_release_bundle_invalid:bundle_name_set"):
        validate_paper2_release_bundle_payload(payload)


def test_bundle_contract_rejects_missing_support_summary(tmp_path: Path) -> None:
    result = build_paper2_release_bundle(
        output_dir=tmp_path / "paper2-release-bundle",
        max_patients_per_regime=1,
    )
    payload = json.loads(
        (result.output_dir / STRESS_TEST_BUNDLE_NAME / BUNDLE_ARTIFACT_MANIFEST_FILENAME).read_text(encoding="utf-8")
    )
    payload.pop("support_summary")

    with pytest.raises(ValueError, match="paper2_bundle_manifest_schema_invalid"):
        validate_paper2_bundle_manifest_payload(payload)


def test_release_bundle_directory_rejects_mismatched_artifact_manifest_sha256(tmp_path: Path) -> None:
    result = build_paper2_release_bundle(
        output_dir=tmp_path / "paper2-release-bundle",
        max_patients_per_regime=1,
    )
    manifest_path = result.output_dir / PAPER2_RELEASE_BUNDLE_MANIFEST_FILENAME
    payload = json.loads(manifest_path.read_text(encoding="utf-8"))
    payload["bundles"][0]["manifest_sha256"] = "0" * 64
    manifest_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")

    with pytest.raises(ValueError, match="paper2_release_bundle_invalid:artifact_manifest_sha256"):
        validate_release_bundle_directory(
            result.output_dir,
            manifest_filename=PAPER2_RELEASE_BUNDLE_MANIFEST_FILENAME,
            artifact_manifest_filename=BUNDLE_ARTIFACT_MANIFEST_FILENAME,
            checksums_filename=PAPER2_RELEASE_BUNDLE_CHECKSUMS_FILENAME,
        )
