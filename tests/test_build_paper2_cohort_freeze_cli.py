from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess
import sys

from tests.paper2_cohort_fixture import make_canonical_bundle


def _cli_env() -> dict[str, str]:
    env = dict(os.environ)
    src_path = str(Path(__file__).resolve().parents[1] / "src")
    existing = env.get("PYTHONPATH")
    env["PYTHONPATH"] = src_path if not existing else f"{src_path}:{existing}"
    return env


def test_build_paper2_cohort_freeze_cli_supports_input_dir_dry_run(tmp_path) -> None:
    bundles_dir = tmp_path / "bundles"
    make_canonical_bundle(
        bundles_dir,
        bundle_name="bundle_a",
        patient_id="patient-a",
        study_subject_id="SUBJ-A",
        site_id="SITE-A",
        visit_prefix="SITEA-V",
    )

    completed = subprocess.run(
        [
            sys.executable,
            "-m",
            "myopia_twin.cli.build_paper2_cohort_freeze",
            "--input-dir",
            str(bundles_dir),
            "--freeze-label",
            "cli-cohort-dry-run",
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
    assert payload["bundle_count"] == 1
    assert payload["patient_count"] == 1


def test_build_paper2_cohort_freeze_cli_writes_expected_outputs_from_manifest(tmp_path) -> None:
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
    manifest_path = tmp_path / "cohort_manifest.json"
    manifest_path.write_text(
        json.dumps(
            {
                "freeze_scope": "site-cohort",
                "bundles": [
                    {"bundle_dir": str(bundle_a)},
                    {"bundle_dir": str(bundle_b)},
                ],
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    output_dir = tmp_path / "freeze"

    completed = subprocess.run(
        [
            sys.executable,
            "-m",
            "myopia_twin.cli.build_paper2_cohort_freeze",
            "--manifest-path",
            str(manifest_path),
            "--freeze-label",
            "cli-cohort",
            "--output-dir",
            str(output_dir),
        ],
        check=False,
        capture_output=True,
        env=_cli_env(),
        text=True,
    )

    assert completed.returncode == 0, completed.stderr
    manifest = json.loads((output_dir / "cohort_freeze_manifest.json").read_text(encoding="utf-8"))
    assert manifest["counts"]["bundle_count"] == 2
    assert (output_dir / "patient_index.csv").exists()
    assert (output_dir / "cluster_manifest.csv").exists()
    assert (output_dir / "cohort_adjudication_table.csv").exists()
    assert (output_dir / "cohort_analysis_population_table.csv").exists()
    assert (output_dir / "cohort_exclusion_log.csv").exists()
    assert (output_dir / "cohort_denominator_summary.csv").exists()
