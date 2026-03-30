from __future__ import annotations

from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]


def _read(path: str) -> str:
    return (REPO_ROOT / path).read_text(encoding="utf-8")


def test_p1_v2_bootstrap_uses_latex_stack_and_master_file_exists() -> None:
    outline = _read("docs/research/P1_V2_OUTLINE.md")
    master = _read("papers/paper1/p1_v2/P1_v2_main.tex")

    assert "Chosen stack: `LaTeX`" in outline
    assert "\\documentclass[11pt]{article}" in master
    assert "\\input{sections/01_abstract.tex}" in master
    assert "\\input{sections/09_software_companion.tex}" in master


def test_p1_v2_outline_and_asset_inventory_freeze_required_sections_and_assets() -> None:
    outline = _read("docs/research/P1_V2_OUTLINE.md")
    inventory = _read("papers/paper1/p1_v2/P1_V2_ASSET_INVENTORY.md")

    for required in (
        "Introduction and scope boundary",
        "Canonical state-space formulation",
        "Inferential boundary by regimes and set-valued inference",
        "Software companion, availability, and reproducibility",
    ):
        assert required in outline

    for asset in (
        "P1_v2_Fig01_Backbone_Model",
        "P1_v2_Fig02_Observation_Provenance_Control",
        "P1_v2_Fig03_Regimes_And_Inferential_Boundary",
        "P1_v2_Table01_Truth_Hierarchy_Claims_Boundary",
        "P1_v2_Table02_Limitations_And_Falsifiers",
    ):
        assert asset in inventory

    assert "P1_v2_Fig00_Clinical_Problem_And_Scope" in inventory
    assert "pending_not_generated" in inventory


def test_p1_v2_section_stubs_preserve_non_clinical_non_validation_boundary() -> None:
    master = _read("papers/paper1/p1_v2/P1_v2_main.tex")
    scenarios = _read("papers/paper1/p1_v2/sections/06_scenarios_multimodal_boundary.tex")
    companion = _read("papers/paper1/p1_v2/sections/09_software_companion.tex")

    assert "research-only, non-clinical, non-causal" in master
    assert "restriction/canonicality support only" in scenarios
    assert "clinical decision support remains blocked" in companion
    assert "research-only and non-causal" in companion
