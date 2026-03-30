from __future__ import annotations

import csv
import json

from myopia_twin.analysis.ranking_stability import run_ranking_stability_analysis
from myopia_twin.report.paper2_ranking_report import build_paper2_ranking_report

from tests.paper2_cohort_fixture import make_ranking_cohort_freeze


def _load_cluster_rows(path):
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def test_paper2_ranking_report_is_explicitly_research_only_and_unapproved(tmp_path) -> None:
    freeze_dir = make_ranking_cohort_freeze(tmp_path)
    outputs = run_ranking_stability_analysis(cohort_freeze_dir=freeze_dir)
    report = build_paper2_ranking_report(
        cohort_freeze_identifier="ranking-cohort",
        cohort_freeze_manifest=json.loads((freeze_dir / "cohort_freeze_manifest.json").read_text(encoding="utf-8")),
        cluster_manifest_rows=_load_cluster_rows(freeze_dir / "cluster_manifest.csv"),
        treatment_provenance_manifest=outputs.treatment_provenance_manifest,
        replay_window_rows=list(outputs.replay_window_rows),
        ranking_table_rows=list(outputs.ranking_table_rows),
        ranking_block_reason_rows=list(outputs.ranking_block_reason_rows),
        min_replay_windows=1,
    )

    assert "research_use_only_model_conditioned_not_validated_for_care" in report
    assert "ranking_stability_is_not_observed_clinical_efficacy" in report
    assert "same_device and harmonized_device are never pooled" in report
    assert "primary_D and sensitivity_only are never collapsed" in report
