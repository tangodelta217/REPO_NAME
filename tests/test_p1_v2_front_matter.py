from __future__ import annotations

from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]


def _read(path: str) -> str:
    return (REPO_ROOT / path).read_text(encoding="utf-8")


def test_p1_v2_front_matter_title_and_companion_teaser_are_governed() -> None:
    main = _read("papers/paper1/p1_v2/P1_v2_main.tex")

    assert "A Deterministic Three-State Digital Twin for Pediatric Axial Myopia" in main
    assert "Companion artifact note:" in main
    assert "claim-boundary auditability" in main
    assert "validated software" in main
    assert "clinical readiness" in main


def test_p1_v2_abstract_keeps_core_claim_surface_and_no_claims() -> None:
    abstract = _read("papers/paper1/p1_v2/sections/01_abstract.tex").lower()

    for required in (
        "deterministic three-state monthly system",
        "provenance-aware observation layer",
        "set-valued inference",
        "abstention",
        "multimodal sidecars are allowed only as initialization, observational restriction, or canonicality support",
        "not a validation study",
    ):
        assert required in abstract
    assert "clinically ready decision system" in abstract


def test_p1_v2_introduction_includes_contribution_paragraph_and_boundary() -> None:
    intro = _read("papers/paper1/p1_v2/sections/02_introduction_scope.tex").lower()

    assert "\\paragraph*{contribution.}" in intro
    assert "artifact-aware and empirically challengeable formulation" in intro
    assert "deterministic three-state backbone" in intro
    assert "provenance-aware observation semantics" in intro
    assert "multimodal restriction rather than multimodal dynamics" in intro
    assert "not present a validation study" in intro or "does not present a validation study" in intro
    assert "misread as proof of clinical readiness" in intro
