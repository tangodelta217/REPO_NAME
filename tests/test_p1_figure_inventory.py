from __future__ import annotations

import json
from pathlib import Path
import re
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "generate_p1_figures.py"
DEFAULT_DIR = ROOT / "figures" / "p1_v2"


def _load_inventory(path: Path) -> dict[str, object]:
    return json.loads(path.read_text(encoding="utf-8"))


def _svg_text(path: Path) -> str:
    raw = path.read_text(encoding="utf-8")
    no_tags = re.sub(r"<[^>]+>", " ", raw)
    return " ".join(no_tags.split())


def test_p1_figure_generator_creates_expected_inventory_and_assets(tmp_path: Path) -> None:
    subprocess.run([sys.executable, str(SCRIPT)], cwd=ROOT, check=True)

    inventory_path = DEFAULT_DIR / "P1_v2_inventory.json"
    assert inventory_path.exists()
    payload = _load_inventory(inventory_path)

    assert payload["contract_version"] == "p1-v2-figure-inventory-v1"
    assert payload["paper_source"] == "papers/paper1/p1_v2/P1_v2_main.tex"
    assert len(payload["assets"]) == 7

    expected = {
        "P1_v2_Fig01_Backbone_Model.svg",
        "P1_v2_Fig02_Observation_Provenance_Control.svg",
        "P1_v2_Fig03_Regimes_And_Inferential_Boundary.svg",
        "P1_v2_Fig04_Companion_And_Availability_Boundary.svg",
        "P1_v2_Table01_Truth_Hierarchy_Claims_Boundary.md",
        "P1_v2_Table02_Limitations_And_Falsifiers.md",
        "P1_v2_Table03_Availability_And_Companion_Boundary.md",
    }
    assert {item["filename"] for item in payload["assets"]} == expected
    assert {item["surface_role"] for item in payload["assets"] if item["kind"] == "figure"} == {
        "journal_upload_figure_asset"
    }
    assert {item["surface_role"] for item in payload["assets"] if item["kind"] == "table"} == {
        "manuscript_embedded_table_source"
    }
    for name in expected:
        assert (DEFAULT_DIR / name).exists(), name


def test_generated_assets_reflect_current_governed_boundaries() -> None:
    fig3 = _svg_text(DEFAULT_DIR / "P1_v2_Fig03_Regimes_And_Inferential_Boundary.svg")
    fig4 = _svg_text(DEFAULT_DIR / "P1_v2_Fig04_Companion_And_Availability_Boundary.svg")
    table3 = (DEFAULT_DIR / "P1_v2_Table03_Availability_And_Companion_Boundary.md").read_text(encoding="utf-8")

    assert "set-valued inference and abstention remain valid outputs" in fig3
    assert "they are not validation tiers" in fig3
    assert "clinical decision support" in fig4.lower()
    assert "blocked." in fig4.lower()
    assert "no doi-backed public" in fig4.lower()
    assert "archive or final public" in fig4.lower()
    assert "release." in fig4.lower()
    assert "| Clinical use boundary | blocked |" in table3
    assert "| Pilot ingestion | partial |" in table3


def test_plan_and_captions_reference_generated_assets_and_repo_only_items() -> None:
    plan = (ROOT / "docs" / "research" / "P1_FIGURE_TABLE_PLAN_v2.md").read_text(encoding="utf-8")
    captions = (ROOT / "docs" / "research" / "P1_CAPTIONS_v2.md").read_text(encoding="utf-8")
    inventory = _load_inventory(DEFAULT_DIR / "P1_v2_inventory.json")

    assert "P1_v2_Fig01_Backbone_Model" in plan
    assert "P1_v2_Table03_Availability_And_Companion_Boundary" in plan
    assert "P1_v2_Fig00_Clinical_Problem_And_Scope" in plan
    assert "P1_v2_Table04_Frozen_Operating_Point_Summary" in plan
    assert "model-conditioned" in captions
    assert "clinically ready" in captions
    assert inventory["repo_only_items"] == [
        {
            "asset_id": "P1_v2_Fig00_Clinical_Problem_And_Scope",
            "status": "not_selected_for_point6_visual_freeze",
        },
        {
            "asset_id": "P1_v2_Table04_Frozen_Operating_Point_Summary",
            "status": "not_selected_for_point6_visual_freeze",
        },
    ]
