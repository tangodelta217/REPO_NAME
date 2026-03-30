from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess
import sys

from myopia_twin.paper2.cohort_freeze_builder import build_paper2_cohort_freeze

from tests.paper2_cohort_fixture import make_canonical_bundle


def _cli_env() -> dict[str, str]:
    env = dict(os.environ)
    src_path = str(Path(__file__).resolve().parents[1] / "src")
    existing = env.get("PYTHONPATH")
    env["PYTHONPATH"] = src_path if not existing else f"{src_path}:{existing}"
    return env


def test_run_paper2_analysis_supports_cohort_freeze_and_site_cluster_resampling(tmp_path) -> None:
    bundles_dir = tmp_path / "bundles"
    make_canonical_bundle(
        bundles_dir,
        bundle_name="bundle_a",
        patient_id="patient-a",
        study_subject_id="SUBJ-A",
        site_id="SITE-A",
        visit_prefix="SITEA-V",
    )
    make_canonical_bundle(
        bundles_dir,
        bundle_name="bundle_b",
        patient_id="patient-b",
        study_subject_id="SUBJ-B",
        site_id="SITE-A",
        visit_prefix="SITEA-W",
    )
    freeze_dir = tmp_path / "freeze"
    build_paper2_cohort_freeze(input_dir=bundles_dir, freeze_label="cohort-analysis").write_output_dir(freeze_dir)
    output_dir = tmp_path / "analysis"

    completed = subprocess.run(
        [
            sys.executable,
            "-m",
            "myopia_twin.cli.run_paper2_analysis",
            str(freeze_dir),
            "--output-dir",
            str(output_dir),
            "--bootstrap-replicates",
            "16",
            "--resampling-unit",
            "site_cluster",
        ],
        check=False,
        capture_output=True,
        env=_cli_env(),
        text=True,
    )

    assert completed.returncode == 0, completed.stderr
    assert "warning: insufficient_site_clusters_for_stable_interpretation:1" in completed.stderr

    bootstrap_manifest = json.loads((output_dir / "bootstrap_settings_manifest.json").read_text(encoding="utf-8"))
    assert bootstrap_manifest["settings"]["resampling_unit"] == "site_cluster"
    assert bootstrap_manifest["cohort_summary"]["patient_count"] == 2
    assert bootstrap_manifest["interpretation_warnings"] == [
        "insufficient_site_clusters_for_stable_interpretation:1"
    ]
    assert (output_dir / "al_forecast_metrics.csv").exists()
    assert (output_dir / "se_forecast_metrics.csv").exists()
    assert (output_dir / "low_confidence_summary.csv").exists()
    assert (output_dir / "identifiability_summary.csv").exists()
    provenance = json.loads((output_dir / "artifact_bundle_provenance.json").read_text(encoding="utf-8"))
    assert provenance["producer_id"] == "myopia_twin.cli.run_paper2_analysis"
    assert provenance["bundle_contract_id"] == "paper2.analysis_bundle_contract.v1"
    assert provenance["bundle_contract_version"] == "paper2-analysis-bundle-contract-v1"
    assert provenance["source_context"]["source_revision_state"] == "unavailable"
    assert any(
        item["artifact_kind"] == "al_forecast_metrics" and len(item["sha256"]) == 64
        for item in provenance["output_artifacts"]
    )
