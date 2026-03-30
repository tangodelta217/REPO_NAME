from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess
import sys

from myopia_twin.paper2.cohort_freeze_builder import build_paper2_cohort_freeze

from tests.paper2_cohort_fixture import make_canonical_bundle, shift_bundle_baseline_date


def _cli_env() -> dict[str, str]:
    env = dict(os.environ)
    src_path = str(Path(__file__).resolve().parents[1] / "src")
    existing = env.get("PYTHONPATH")
    env["PYTHONPATH"] = src_path if not existing else f"{src_path}:{existing}"
    return env


def _freeze_dir(tmp_path) -> Path:
    bundles_dir = tmp_path / "bundles"
    bundle_a = make_canonical_bundle(
        bundles_dir,
        bundle_name="bundle_a",
        patient_id="patient-a",
        study_subject_id="SUBJ-A",
        site_id="SITE-A",
        visit_prefix="SITEA-V",
    )
    bundle_b = make_canonical_bundle(
        bundles_dir,
        bundle_name="bundle_b",
        patient_id="patient-b",
        study_subject_id="SUBJ-B",
        site_id="SITE-B",
        visit_prefix="SITEB-V",
    )
    shift_bundle_baseline_date(bundle_a, "2026-01-15")
    shift_bundle_baseline_date(bundle_b, "2026-07-15")
    manifest_path = tmp_path / "cohort_manifest.json"
    manifest_path.write_text(
        """{
  "freeze_scope": "transportability-demo",
  "baseline_period_mode": "quarter",
  "bundles": [
    {"bundle_dir": "%s"},
    {"bundle_dir": "%s"}
  ]
}
"""
        % (bundle_a, bundle_b),
        encoding="utf-8",
    )
    freeze_dir = tmp_path / "freeze"
    build_paper2_cohort_freeze(manifest_path=manifest_path, freeze_label="transportability-demo").write_output_dir(
        freeze_dir
    )
    return freeze_dir


def test_run_paper2_transportability_cli_writes_expected_outputs(tmp_path) -> None:
    freeze_dir = _freeze_dir(tmp_path)
    output_dir = tmp_path / "out"
    completed = subprocess.run(
        [
            sys.executable,
            "-m",
            "myopia_twin.cli.run_paper2_transportability",
            str(freeze_dir),
            "--output-dir",
            str(output_dir),
            "--split-policy",
            "both",
            "--min-test-eye-series",
            "1",
            "--min-site-clusters",
            "2",
        ],
        check=False,
        capture_output=True,
        env=_cli_env(),
        text=True,
    )

    assert completed.returncode == 0, completed.stderr
    manifest = json.loads((output_dir / "validation_split_manifest.json").read_text(encoding="utf-8"))
    assert manifest["split_policy"] == "both"
    assert (output_dir / "fold_index.csv").exists()
    assert (output_dir / "temporal_validation_table.csv").exists()
    assert (output_dir / "iecv_validation_table.csv").exists()
    assert (output_dir / "heterogeneity_summary.csv").exists()
    assert (output_dir / "transportability_report.md").exists()


def test_run_paper2_transportability_cli_supports_dry_run(tmp_path) -> None:
    freeze_dir = _freeze_dir(tmp_path)
    completed = subprocess.run(
        [
            sys.executable,
            "-m",
            "myopia_twin.cli.run_paper2_transportability",
            str(freeze_dir),
            "--dry-run",
        ],
        check=False,
        capture_output=True,
        env=_cli_env(),
        text=True,
    )

    assert completed.returncode == 0, completed.stderr
    payload = json.loads(completed.stdout)
    assert payload["status"] == "dry_run_ok"
    assert payload["split_policy"] == "both"
