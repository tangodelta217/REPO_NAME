from __future__ import annotations

import json
from pathlib import Path

from myopia_twin.governance import classified_legacy_paths, load_legacy_residual_status


ROOT = Path(__file__).resolve().parents[1]


def test_current_public_release_paths_do_not_expose_rc1_language() -> None:
    payload = load_legacy_residual_status()
    public_paths = payload["public_release_paths_checked"]
    banned_fragments = ("rc1", "v0.1.0-rc1", "ready_to_tag_internal_rc1")

    for relative_path in public_paths:
        path = ROOT / relative_path
        text = path.read_text(encoding="utf-8")
        lowered = text.lower()
        for fragment in banned_fragments:
            assert fragment not in lowered, (relative_path, fragment)


def test_historical_rc1_surfaces_are_explicitly_classified_and_labeled() -> None:
    legacy_doc_paths = classified_legacy_paths("legacy_doc_only")

    assert "docs/implementation/V1_CERTIFICATION_MATRIX.md" in legacy_doc_paths
    matrix_text = (ROOT / "docs" / "implementation" / "V1_CERTIFICATION_MATRIX.md").read_text(
        encoding="utf-8"
    ).lower()
    assert "artefacto historico" in matrix_text
    assert "no es la postura de release actual" in matrix_text

    rc1_manifest = json.loads((ROOT / "release" / "research_rc1_manifest.json").read_text(encoding="utf-8"))
    assert rc1_manifest["manifest_version"] == "research-rc1-manifest-v1"
    assert "release/research_rc1_manifest.json" in classified_legacy_paths("explicitly_regression_only")
