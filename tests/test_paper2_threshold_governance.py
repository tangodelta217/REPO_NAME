from __future__ import annotations

import csv
from pathlib import Path

from myopia_twin.experiments.acceptance import load_acceptance_config


ROOT = Path(__file__).resolve().parents[1]
DOSSIER_PATH = ROOT / "docs" / "research" / "PAPER2_THRESHOLD_DOSSIER_v1.md"
CSV_PATH = ROOT / "docs" / "research" / "PAPER2_THRESHOLD_EVIDENCE_TABLE_v1.csv"
GOVERNANCE_PATH = ROOT / "docs" / "implementation" / "PAPER2_THRESHOLD_GOVERNANCE_v1.md"
ACCEPTANCE_DOC_PATH = ROOT / "docs" / "implementation" / "PAPER2_ACCEPTANCE_v1.md"


def test_threshold_governance_artifacts_are_linked_and_thresholds_remain_null() -> None:
    config = load_acceptance_config()

    assert config["source_doc"] == "docs/research/PAPER2_THRESHOLD_DOSSIER_v1.md"
    assert config["scientific_context_doc"] == "docs/research/PAPER_2_IDENTIFIABILITY.md"
    assert config["threshold_evidence_table"] == "docs/research/PAPER2_THRESHOLD_EVIDENCE_TABLE_v1.csv"
    assert config["implementation_governance_doc"] == "docs/implementation/PAPER2_THRESHOLD_GOVERNANCE_v1.md"
    assert config["threshold_policy"] == "missing_threshold_is_blocking"

    assert DOSSIER_PATH.exists()
    assert CSV_PATH.exists()
    assert GOVERNANCE_PATH.exists()

    governance_text = GOVERNANCE_PATH.read_text(encoding="utf-8")
    acceptance_text = ACCEPTANCE_DOC_PATH.read_text(encoding="utf-8")

    assert "docs/research/PAPER2_THRESHOLD_DOSSIER_v1.md" in governance_text
    assert "docs/research/PAPER2_THRESHOLD_EVIDENCE_TABLE_v1.csv" in governance_text
    assert "docs/research/PAPER2_THRESHOLD_DOSSIER_v1.md" in acceptance_text
    assert "docs/implementation/PAPER2_THRESHOLD_GOVERNANCE_v1.md" in acceptance_text

    rows = {}
    with CSV_PATH.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            rows[row["metric_key"]] = row

    assert set(rows) == set(config["thresholds"])

    for metric_key, threshold in config["thresholds"].items():
        comparator = "min" if metric_key == "ranking_stability" else "max"
        assert threshold[comparator] is None
        assert threshold["scientific_status"] == "todo_blocking"

        for field in (
            "display_name",
            "note",
            "established_evidence",
            "working_hypothesis",
            "design_choice",
            "speculation",
            "why_blocked",
            "what_pilot_data_would_unlock",
        ):
            assert isinstance(threshold[field], str)
            assert threshold[field].strip()

        csv_row = rows[metric_key]
        assert csv_row["metric_name_for_dossier"] == threshold["display_name"]
        assert csv_row["comparator"] == comparator
        assert csv_row["threshold_value"] == "null"
        assert csv_row["why_blocked"] == threshold["why_blocked"]
        assert csv_row["what_pilot_data_would_unlock"] == threshold["what_pilot_data_would_unlock"]
