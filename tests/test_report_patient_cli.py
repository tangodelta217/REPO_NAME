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


def test_report_patient_cli_emits_json_and_markdown(tmp_path) -> None:
    output_dir = tmp_path / "reports"
    input_path = Path(__file__).resolve().parents[1] / "examples" / "patient_longitudinal_minimal.json"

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
            "6"
        ],
        check=False,
        capture_output=True,
        env=_cli_env(),
        text=True,
    )

    assert completed.returncode == 0, completed.stderr
    fit_json = json.loads((output_dir / "fit_report_OD.json").read_text(encoding="utf-8"))
    counter_json = json.loads((output_dir / "counterfactual_report_OD.json").read_text(encoding="utf-8"))
    fit_md = (output_dir / "fit_report_OD.md").read_text(encoding="utf-8")
    counter_md = (output_dir / "counterfactual_report_OD.md").read_text(encoding="utf-8")
    admissible_csv = (output_dir / "admissible_set_audit_OD.csv").read_text(encoding="utf-8")

    assert fit_json["contract_version"] == "fit-result-v1"
    assert fit_json["status"] == "low_confidence"
    assert fit_json["fit_support_status"] == "supported"
    assert fit_json["set_valued_support_status"] == "low_confidence"
    assert counter_json["contract_version"] == "counterfactual-output-contract-v1"
    assert counter_json["status"] == "low_confidence"
    assert counter_json["ranking"]["robust_counterfactual_status"] == "gray_zone"
    assert "# Fit Report" in fit_md
    assert "# Counterfactual Output" in counter_md
    assert "admissible_member_index" in admissible_csv
