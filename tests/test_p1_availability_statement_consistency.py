from __future__ import annotations

import json
from pathlib import Path

import myopia_twin


REPO_ROOT = Path(__file__).resolve().parents[1]


def _read(path: str) -> str:
    return (REPO_ROOT / path).read_text(encoding="utf-8")


def test_p1_software_companion_statement_tracks_current_release_and_archive_status() -> None:
    archive = json.loads(_read("data/contracts/archive_readiness_status_v1.json"))
    release = json.loads(_read("data/contracts/release_posture_status_v1.json"))
    public_rc = json.loads(_read("data/contracts/public_release_candidate_status_v1.json"))
    text = _read("docs/research/P1_SOFTWARE_COMPANION_STATEMENT_v1.md")

    assert archive["status"] in text
    assert public_rc["status"] in text
    assert release["release_scope"] in text
    assert myopia_twin.__version__ in text
    assert "clinical decision support remains blocked" in text.lower()
    assert "research-only" in text.lower()
    assert "non-causal" in text.lower()


def test_p1_variants_cover_required_editorial_contexts_and_boundaries() -> None:
    text = _read("docs/research/P1_AVAILABILITY_STATEMENT_VARIANTS.md").lower()

    assert "current frozen variant for the submission freeze" in text
    assert "recommended variant for arxiv preprint" in text
    assert "recommended variant for journal submission without public doi yet" in text
    assert "recommended variant for companion release note" in text
    assert "metadata_ready_not_archivable" in text
    assert "release_candidate_blocked" in text
    assert "clinical decision support remains blocked" in text
    assert "research-only" in text
    assert "non-causal" in text
    assert "final author confirmation" in text


def test_p1_availability_docs_name_companion_artifacts_without_inventing_archive_facts() -> None:
    companion = _read("docs/research/P1_SOFTWARE_COMPANION_STATEMENT_v1.md")
    variants = _read("docs/research/P1_AVAILABILITY_STATEMENT_VARIANTS.md")
    combined = f"{companion}\n{variants}"

    for required in (
        "CITATION.cff",
        "codemeta.json",
        "P1 ancillary pack",
        "credibility evidence pack",
        "frozen-prior lineage",
    ):
        assert required in combined

    assert "HUMAN_INPUT_REQUIRED_REPOSITORY_URL" not in combined

    assert "validated software" in combined
    assert "licensed under" in combined
    assert "do not say" in combined.lower()


def test_p1_active_availability_surfaces_share_the_same_holding_route_language() -> None:
    combined = "\n".join(
        [
            _read("papers/paper1/p1_v2/sections/09_software_companion.tex"),
            _read("papers/paper1/p1_v2/sections/11_appendix_artifacts.tex"),
            _read("papers/paper1/submission/P1_DISCLOSURES.md"),
            _read("papers/paper1/submission/P1_DATA_CODE_AVAILABILITY_DRAFT.md"),
            _read("papers/paper1/manuscript/P1_TITLE_PAGE.md"),
            _read("papers/paper1/submission/P1_PORTAL_UPLOAD_MAP.md"),
        ]
    ).lower()

    assert "version-controlled repository" in combined
    assert "final author confirmation" in combined
    assert "canonical public repository url" in combined
    assert "completed public software release" in combined


def test_p1_availability_docs_keep_no_dataset_and_multimodal_boundaries_visible() -> None:
    combined = (
        _read("docs/research/P1_SOFTWARE_COMPANION_STATEMENT_v1.md")
        + "\n"
        + _read("docs/research/P1_AVAILABILITY_STATEMENT_VARIANTS.md")
    ).lower()

    assert "does not report a new empirical dataset" in combined
    assert "multimodal translator" in combined
    assert "parameter inference" in combined
    assert "therapeutic ranking" in combined
