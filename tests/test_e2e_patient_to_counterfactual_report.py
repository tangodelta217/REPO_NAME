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


def test_e2e_patient_to_counterfactual_report_matches_golden(tmp_path) -> None:
    output_dir = tmp_path / "reports"
    input_path = Path(__file__).resolve().parents[1] / "examples" / "patient_longitudinal_minimal.json"
    golden_path = (
        Path(__file__).resolve().parents[1] / "tests" / "golden" / "clinical_pipeline_counterfactual_v1.json"
    )

    completed = subprocess.run(
        [
            sys.executable,
            "-m",
            "myopia_twin.cli.report_patient",
            str(input_path),
            "--output-dir",
            str(output_dir),
            "--coarse-grid-points",
            "5",
            "--refine-grid-points",
            "5",
            "--counterfactual-horizon-months",
            "6",
        ],
        check=False,
        capture_output=True,
        env=_cli_env(),
        text=True,
    )

    assert completed.returncode == 0, completed.stderr
    actual = json.loads((output_dir / "counterfactual_report_OD.json").read_text(encoding="utf-8"))
    expected = json.loads(golden_path.read_text(encoding="utf-8"))

    assert (output_dir / "counterfactual_report_OD.md").exists()
    assert actual == expected
