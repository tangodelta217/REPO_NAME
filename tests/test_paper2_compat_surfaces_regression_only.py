from __future__ import annotations

import json
from pathlib import Path

import myopia_twin.paper2 as paper2
from myopia_twin.governance import legacy_residual_entry
from myopia_twin.paper2.acceptance_input_assembler import assemble_paper2_acceptance_input
from myopia_twin.paper2.artifact_contracts import PAPER2_ACCEPTANCE_INPUT_MANIFEST_FILENAME
from tests.test_paper2_acceptance_snapshot import (
    _analysis_bundle_dir,
    _fixture_dirs,
    _ranking_bundle_dir,
    _synthetic_recovery_bundle_dir,
)


ROOT = Path(__file__).resolve().parents[1]


def test_assembled_collection_manifest_marks_legacy_fallback_as_not_allowed(tmp_path) -> None:
    _, analysis_dir = _fixture_dirs(tmp_path)
    manifest_path = analysis_dir / PAPER2_ACCEPTANCE_INPUT_MANIFEST_FILENAME
    manifest_path.unlink()
    lineage_path = analysis_dir / "paper2_acceptance_lineage_manifest.json"
    lineage_path.unlink()

    assemble_paper2_acceptance_input(
        analysis_bundle=_analysis_bundle_dir(analysis_dir),
        ranking_bundle=_ranking_bundle_dir(analysis_dir),
        synthetic_recovery_bundle=_synthetic_recovery_bundle_dir(analysis_dir),
        output_root=analysis_dir,
    )

    payload = json.loads(manifest_path.read_text(encoding="utf-8"))
    assert payload["layout_mode"] == "aggregated_bundle_collection"
    assert payload["allow_legacy_flat_fallback"] is False


def test_paper2_compat_residual_is_frozen_as_non_release_or_regression_only() -> None:
    residual = legacy_residual_entry("B06")
    classified_paths = {item["path"]: item["classification"] for item in residual["classified_paths"]}

    assert residual["status"] == "still_open_narrowed"
    assert classified_paths["src/myopia_twin/paper2/acceptance_input_assembler.py"] == "non_release_surface"
    assert classified_paths["src/myopia_twin/paper2/artifact_contracts.py"] == "explicitly_regression_only"
    assert "build_paper2_release_bundle" in paper2.__all__
    assert "assemble_paper2_acceptance_input" not in paper2.__all__
    assert "artifact_contracts" not in paper2.__all__


def test_paper2_compat_regression_paths_and_release_guards_exist() -> None:
    residual = legacy_residual_entry("B06")

    for path_entry in residual["classified_paths"]:
        assert (ROOT / path_entry["path"]).exists(), path_entry["path"]
    for path in residual["release_guards"]:
        assert (ROOT / path).exists(), path
