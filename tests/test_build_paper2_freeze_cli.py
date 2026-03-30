from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess
import sys

from myopia_twin.io.pilot_bundle_builder import build_patient_longitudinal_bundle


def _cli_env() -> dict[str, str]:
    env = dict(os.environ)
    src_path = str(Path(__file__).resolve().parents[1] / "src")
    existing = env.get("PYTHONPATH")
    env["PYTHONPATH"] = src_path if not existing else f"{src_path}:{existing}"
    return env


def _prepare_inputs(tmp_path) -> tuple[Path, Path, Path, Path, Path]:
    bundle_dir = Path(__file__).resolve().parents[1] / "examples" / "raw_pilot_bundle_example"
    canonical_dir = tmp_path / "canonical"
    build_patient_longitudinal_bundle(bundle_dir).write_output_dir(canonical_dir)
    return (
        canonical_dir / "patient_longitudinal.json",
        canonical_dir / "qc_summary.json",
        canonical_dir / "blocked_cases.json",
        canonical_dir / "provenance_manifest.json",
        bundle_dir / "raw_bundle_manifest.json",
    )


def test_build_paper2_freeze_cli_supports_dry_run(tmp_path) -> None:
    patient_path, qc_path, blocked_path, provenance_path, raw_manifest_path = _prepare_inputs(tmp_path)

    completed = subprocess.run(
        [
            sys.executable,
            "-m",
            "myopia_twin.cli.build_paper2_freeze",
            str(patient_path),
            str(qc_path),
            str(blocked_path),
            str(provenance_path),
            "--raw-manifest",
            str(raw_manifest_path),
            "--freeze-label",
            "cli-dry-run",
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
    assert payload["freeze_label"] == "cli-dry-run"
    assert payload["patient_id"] == "demo-raw-001"
    assert payload["analysis_population_rows"] > 0


def test_build_paper2_freeze_cli_writes_expected_outputs(tmp_path) -> None:
    patient_path, qc_path, blocked_path, provenance_path, raw_manifest_path = _prepare_inputs(tmp_path)
    output_dir = tmp_path / "freeze"

    completed = subprocess.run(
        [
            sys.executable,
            "-m",
            "myopia_twin.cli.build_paper2_freeze",
            str(patient_path),
            str(qc_path),
            str(blocked_path),
            str(provenance_path),
            "--raw-manifest",
            str(raw_manifest_path),
            "--freeze-label",
            "cli-freeze",
            "--output-dir",
            str(output_dir),
        ],
        check=False,
        capture_output=True,
        env=_cli_env(),
        text=True,
    )

    assert completed.returncode == 0, completed.stderr
    manifest = json.loads((output_dir / "freeze_manifest.json").read_text(encoding="utf-8"))
    assert manifest["freeze_label"] == "cli-freeze"
    assert manifest["counts"]["raw_manifest_count"] == 1
    assert (output_dir / "adjudication_table.csv").exists()
    assert (output_dir / "analysis_population_table.csv").exists()
    assert (output_dir / "exclusion_log.csv").exists()
