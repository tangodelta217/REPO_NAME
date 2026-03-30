from __future__ import annotations

import json
from pathlib import Path

from jsonschema import Draft7Validator

from myopia_twin.paper2.bundle_contract import (
    load_paper2_bundle_manifest_schema,
    load_paper2_release_bundle_schema,
)
from myopia_twin.paper2.release_bundle import (
    BUNDLE_ARTIFACT_MANIFEST_FILENAME,
    HAPPY_PATH_DEMO_BUNDLE_NAME,
    PAPER2_RELEASE_BUNDLE_MANIFEST_FILENAME,
    STRESS_TEST_BUNDLE_NAME,
    build_paper2_release_bundle,
)


def test_bundle_artifact_manifests_validate_against_external_schema(tmp_path: Path) -> None:
    result = build_paper2_release_bundle(
        output_dir=tmp_path / "paper2-release-bundle",
        max_patients_per_regime=1,
    )
    schema = load_paper2_bundle_manifest_schema()

    for bundle_name in (STRESS_TEST_BUNDLE_NAME, HAPPY_PATH_DEMO_BUNDLE_NAME):
        payload = json.loads(
            (result.output_dir / bundle_name / BUNDLE_ARTIFACT_MANIFEST_FILENAME).read_text(encoding="utf-8")
        )
        errors = sorted(
            Draft7Validator(schema).iter_errors(payload),
            key=lambda item: (list(item.absolute_path), item.message),
        )
        assert not errors


def test_top_level_release_bundle_manifest_validates_against_external_schema(tmp_path: Path) -> None:
    result = build_paper2_release_bundle(
        output_dir=tmp_path / "paper2-release-bundle",
        max_patients_per_regime=1,
    )
    schema = load_paper2_release_bundle_schema()
    payload = json.loads((result.output_dir / PAPER2_RELEASE_BUNDLE_MANIFEST_FILENAME).read_text(encoding="utf-8"))
    errors = sorted(
        Draft7Validator(schema).iter_errors(payload),
        key=lambda item: (list(item.absolute_path), item.message),
    )

    assert not errors
