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


def _run_report_patient(
    *,
    input_name: str,
    output_dir: Path,
    extra_args: list[str] | None = None,
) -> dict[str, object]:
    input_path = Path(__file__).resolve().parents[1] / "examples" / input_name
    completed = subprocess.run(
        [
            sys.executable,
            "-m",
            "myopia_twin.cli.report_patient",
            str(input_path),
            "--output-dir",
            str(output_dir),
            *(extra_args or []),
        ],
        check=False,
        capture_output=True,
        env=_cli_env(),
        text=True,
    )
    assert completed.returncode == 0, completed.stderr
    return json.loads((output_dir / "counterfactual_report_OD.json").read_text(encoding="utf-8"))


def test_report_patient_smoke_emits_evaluable_gray_zone_and_abstain_statuses(tmp_path) -> None:
    evaluable = _run_report_patient(
        input_name="patient_longitudinal_smoke_evaluable.json",
        output_dir=tmp_path / "evaluable",
        extra_args=["--beta-c-library", "weak_ranked_structural", "--counterfactual-horizon-months", "6"],
    )
    gray_zone = _run_report_patient(
        input_name="patient_longitudinal_minimal.json",
        output_dir=tmp_path / "gray_zone",
    )
    abstain = _run_report_patient(
        input_name="patient_longitudinal_smoke_abstain.json",
        output_dir=tmp_path / "abstain",
    )

    assert evaluable["ranking"]["robust_counterfactual_status"] == "evaluable"
    assert gray_zone["ranking"]["robust_counterfactual_status"] == "gray_zone"
    assert abstain["ranking"]["robust_counterfactual_status"] == "abstain"

    assert (tmp_path / "evaluable" / "admissible_set_audit_OD.csv").exists()
    assert (tmp_path / "gray_zone" / "admissible_set_audit_OD.csv").exists()
    assert (tmp_path / "abstain" / "admissible_set_audit_OD.csv").exists()
