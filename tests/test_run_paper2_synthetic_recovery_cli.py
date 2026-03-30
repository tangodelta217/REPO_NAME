from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess
import sys

from tests.paper2_cohort_fixture import make_recovery_cohort_freeze


def _cli_env() -> dict[str, str]:
    env = dict(os.environ)
    src_path = str(Path(__file__).resolve().parents[1] / "src")
    existing = env.get("PYTHONPATH")
    env["PYTHONPATH"] = src_path if not existing else f"{src_path}:{existing}"
    return env


def test_run_paper2_synthetic_recovery_cli_writes_expected_outputs(tmp_path) -> None:
    freeze_dir = make_recovery_cohort_freeze(tmp_path)
    output_dir = tmp_path / "out"
    completed = subprocess.run(
        [
            sys.executable,
            "-m",
            "myopia_twin.cli.run_paper2_synthetic_recovery",
            str(freeze_dir),
            "--output-dir",
            str(output_dir),
            "--replicates",
            "2",
            "--seed",
            "7",
        ],
        check=False,
        capture_output=True,
        env=_cli_env(),
        text=True,
    )

    assert completed.returncode == 0, completed.stderr
    assert (output_dir / "replay_design_manifest.json").exists()
    assert (output_dir / "synthetic_truth_manifest.json").exists()
    assert (output_dir / "synthetic_recovery_results.csv").exists()
    assert (output_dir / "parameter_recovery_error.csv").exists()
    assert (output_dir / "recovery_block_reasons.csv").exists()
    provenance = json.loads((output_dir / "artifact_bundle_provenance.json").read_text(encoding="utf-8"))
    assert provenance["producer_id"] == "myopia_twin.cli.run_paper2_synthetic_recovery"
    assert provenance["bundle_contract_id"] == "paper2.synthetic_recovery_bundle_contract.v1"
    assert provenance["bundle_contract_version"] == "paper2-synthetic-recovery-bundle-contract-v1"
    assert provenance["source_context"]["source_revision_state"] == "unavailable"
    assert any(
        item["artifact_kind"] == "parameter_recovery_error" and len(item["sha256"]) == 64
        for item in provenance["output_artifacts"]
    )
    report = (output_dir / "paper2_recovery_report.md").read_text(encoding="utf-8")
    assert "research_use_only_not_validated_for_care" in report
    assert "no_threshold_is_modified_or_approved_by_this_report" in report


def test_run_paper2_synthetic_recovery_cli_supports_dry_run(tmp_path) -> None:
    freeze_dir = make_recovery_cohort_freeze(tmp_path)
    completed = subprocess.run(
        [
            sys.executable,
            "-m",
            "myopia_twin.cli.run_paper2_synthetic_recovery",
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
    assert payload["replay_template_count"] > 0
    assert payload["evaluable_recovery_cases"] >= 0
