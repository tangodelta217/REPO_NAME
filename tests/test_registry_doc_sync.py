from __future__ import annotations

from pathlib import Path

from myopia_twin.data_registry import (
    load_priority_doc_manifest,
    load_registry_doc_manifest,
    validate_registry_doc_sync,
)


REPO_ROOT = Path(__file__).resolve().parents[1]


def test_registry_docs_have_machine_readable_sync_manifests() -> None:
    registry_manifest = load_registry_doc_manifest(REPO_ROOT / "docs" / "data" / "REAL_DATA_REGISTRY.md")
    priority_manifest = load_priority_doc_manifest(REPO_ROOT / "docs" / "data" / "DATASET_PRIORITY_RANKING.md")

    assert registry_manifest["executive_target"] == "aces_anyang_childhood_eye_study"
    assert priority_manifest["executive_target"] == "aces_anyang_childhood_eye_study"


def test_registry_docs_and_machine_readable_registry_stay_in_sync() -> None:
    report = validate_registry_doc_sync(REPO_ROOT)

    assert report.valid is True
    assert report.errors == ()
