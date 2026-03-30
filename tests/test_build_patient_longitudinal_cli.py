from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess
import sys


def _cli_env() -> dict[str, str]:
    env = dict(os.environ)
    src_path = str(Path(__file__).resolve().parents[1] / "src")
    existing = env.get("PYTHONPATH")
    env["PYTHONPATH"] = src_path if not existing else f"{src_path}:{existing}"
    return env


def test_build_patient_longitudinal_cli_writes_expected_outputs(tmp_path) -> None:
    output_dir = tmp_path / "built"
    bundle_dir = Path(__file__).resolve().parents[1] / "examples" / "raw_pilot_bundle_example"

    completed = subprocess.run(
        [
            sys.executable,
            "-m",
            "myopia_twin.cli.build_patient_longitudinal",
            str(bundle_dir),
            "--output-dir",
            str(output_dir),
        ],
        check=False,
        capture_output=True,
        env=_cli_env(),
        text=True,
    )

    assert completed.returncode == 0, completed.stderr
    patient_payload = json.loads((output_dir / "patient_longitudinal.json").read_text(encoding="utf-8"))
    qc_summary = json.loads((output_dir / "qc_summary.json").read_text(encoding="utf-8"))
    blocked_cases = json.loads((output_dir / "blocked_cases.json").read_text(encoding="utf-8"))
    manifest = json.loads((output_dir / "provenance_manifest.json").read_text(encoding="utf-8"))

    assert patient_payload["patient_id"] == "demo-raw-001"
    assert qc_summary["summary"]["block_count"] == 1
    assert blocked_cases["summary"]["unsupported_eye_count"] == 2
    assert manifest["bundle_status"] == "has_blocked_cases"


def test_build_patient_longitudinal_cli_supports_dry_run(tmp_path) -> None:
    bundle_dir = Path(__file__).resolve().parents[1] / "examples" / "raw_pilot_bundle_example"

    completed = subprocess.run(
        [
            sys.executable,
            "-m",
            "myopia_twin.cli.build_patient_longitudinal",
            str(bundle_dir),
            "--dry-run",
            "--patient-id",
            "demo-raw-001",
        ],
        check=False,
        capture_output=True,
        env=_cli_env(),
        text=True,
    )

    assert completed.returncode == 0, completed.stderr
    payload = json.loads(completed.stdout)
    assert payload["status"] == "dry_run_ok"
    assert payload["blocked_visit_count"] == 1
    assert payload["patient_id"] == "demo-raw-001"
