from __future__ import annotations

import json
from pathlib import Path

from myopia_twin.paper2.release_builder import PAPER2_RELEASE_MANIFEST_FILENAME, build_paper2_release
from myopia_twin.paper2.release_bundle import PAPER2_RELEASE_BUNDLE_MANIFEST_FILENAME, build_paper2_release_bundle
from myopia_twin.paper2.rocrate_export import (
    RO_CRATE_METADATA_FILENAME,
    detect_paper2_surface_kind,
    export_paper2_rocrate,
    validate_paper2_rocrate_minimum,
)
from tests.test_paper2_release_builder import _materialize_governance_outputs
from tests.test_paper2_acceptance_snapshot import _fixture_dirs


def test_export_release_bundle_rocrate_writes_minimum_metadata(tmp_path: Path) -> None:
    bundle = build_paper2_release_bundle(
        output_dir=tmp_path / "paper2-release-bundle",
        max_patients_per_regime=1,
    )

    result = export_paper2_rocrate(bundle.output_dir)

    assert result.surface_kind == "paper2_release_bundle"
    assert result.metadata_path == bundle.output_dir / RO_CRATE_METADATA_FILENAME
    assert detect_paper2_surface_kind(bundle.output_dir) == "paper2_release_bundle"
    validation = validate_paper2_rocrate_minimum(bundle.output_dir)
    assert PAPER2_RELEASE_BUNDLE_MANIFEST_FILENAME in validation["part_ids"]
    payload = json.loads((bundle.output_dir / RO_CRATE_METADATA_FILENAME).read_text(encoding="utf-8"))
    assert payload["paper2_surface_kind"] == "paper2_release_bundle"


def test_export_governance_release_rocrate_in_place(tmp_path: Path) -> None:
    freeze_dir, collection_root = _fixture_dirs(tmp_path)
    _materialize_governance_outputs(freeze_dir, collection_root)
    release_dir = tmp_path / "release"
    build_paper2_release(collection_root=collection_root, output_release_dir=release_dir)

    result = export_paper2_rocrate(release_dir)

    assert result.surface_kind == "paper2_governance_release"
    assert detect_paper2_surface_kind(release_dir) == "paper2_governance_release"
    validation = validate_paper2_rocrate_minimum(release_dir)
    assert PAPER2_RELEASE_MANIFEST_FILENAME in validation["part_ids"]
    payload = json.loads((release_dir / RO_CRATE_METADATA_FILENAME).read_text(encoding="utf-8"))
    assert payload["paper2_surface_kind"] == "paper2_governance_release"


def test_export_paper2_rocrate_can_materialize_copy(tmp_path: Path) -> None:
    bundle = build_paper2_release_bundle(
        output_dir=tmp_path / "paper2-release-bundle",
        max_patients_per_regime=1,
    )
    crate_dir = tmp_path / "rocrate-copy"

    result = export_paper2_rocrate(bundle.output_dir, output_dir=crate_dir)

    assert result.output_dir == crate_dir
    assert (crate_dir / RO_CRATE_METADATA_FILENAME).exists()
    assert (crate_dir / PAPER2_RELEASE_BUNDLE_MANIFEST_FILENAME).exists()
    assert validate_paper2_rocrate_minimum(crate_dir)["part_count"] >= 4
