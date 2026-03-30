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


def test_fit_patient_cli_runs_end_to_end_on_example(tmp_path) -> None:
    output_path = tmp_path / "fit_result.json"
    example_path = Path(__file__).resolve().parents[1] / "examples" / "patient_longitudinal_minimal.json"

    completed = subprocess.run(
        [
            sys.executable,
            "-m",
            "myopia_twin.cli.fit_patient",
            str(example_path),
            "--output",
            str(output_path),
            "--coarse-grid-points",
            "5",
            "--refine-grid-points",
            "5",
        ],
        check=False,
        capture_output=True,
        env=_cli_env(),
        text=True,
    )

    assert completed.returncode == 0, completed.stderr
    payload = json.loads(output_path.read_text(encoding="utf-8"))
    assert payload["status"] == "ok"
    assert payload["schema_validation"]["valid"]
    assert payload["results_by_eye"]["OD"]["status"] == "low_confidence"
    assert payload["results_by_eye"]["OS"]["status"] == "low_confidence"
    assert payload["results_by_eye"]["OD"]["fit_support_status"] == "supported"
    assert payload["results_by_eye"]["OD"]["set_valued_support_status"] == "low_confidence"
    assert payload["results_by_eye"]["OD"]["regime"] == "D"


def test_fit_patient_cli_returns_explicit_unsupported_for_regime_b(tmp_path) -> None:
    input_path = tmp_path / "patient_b.json"
    output_path = tmp_path / "fit_result_b.json"
    input_path.write_text(
        """{
  "patient_id": "demo-b",
  "date_of_birth": "2015-01-15",
  "sex": "female",
  "parental_myopia_count": 0,
  "visits": [
    {
      "visit_date": "2024-01-15",
      "eyes": [
        {
          "eye": "OD",
          "spherical_equivalent_cycloplegic_D": -1.0,
          "cycloplegia_flag": true,
          "keratometry_D": 43.0
        }
      ]
    }
  ]
}
""",
        encoding="utf-8",
    )

    completed = subprocess.run(
        [
            sys.executable,
            "-m",
            "myopia_twin.cli.fit_patient",
            str(input_path),
            "--output",
            str(output_path),
        ],
        check=False,
        capture_output=True,
        env=_cli_env(),
        text=True,
    )

    assert completed.returncode == 0, completed.stderr
    payload = json.loads(output_path.read_text(encoding="utf-8"))
    assert payload["results_by_eye"]["OD"]["status"] == "unsupported_for_individual_fit"
    assert payload["results_by_eye"]["OD"]["reason"] == "regime_b_without_axial_length"
