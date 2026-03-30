from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess
import sys

from tests.test_paper2_acceptance_snapshot import _fixture_dirs


def _cli_env() -> dict[str, str]:
    env = dict(os.environ)
    src_path = str(Path(__file__).resolve().parents[1] / "src")
    existing = env.get("PYTHONPATH")
    env["PYTHONPATH"] = src_path if not existing else f"{src_path}:{existing}"
    return env


def test_build_paper2_threshold_note_cli_writes_expected_outputs_and_does_not_mutate_config(tmp_path) -> None:
    freeze_dir, analysis_dir = _fixture_dirs(tmp_path)
    output_dir = tmp_path / "out"
    config_path = Path("config/paper2_acceptance_v1.json")
    before = config_path.read_text(encoding="utf-8")

    completed = subprocess.run(
        [
            sys.executable,
            "-m",
            "myopia_twin.cli.build_paper2_threshold_note",
            str(freeze_dir),
            str(analysis_dir),
            "--config-path",
            str(config_path),
            "--output-dir",
            str(output_dir),
        ],
        check=False,
        capture_output=True,
        env=_cli_env(),
        text=True,
    )

    assert completed.returncode == 0, completed.stderr
    assert (output_dir / "paper2_acceptance_snapshot.json").exists()
    assert (output_dir / "paper2_acceptance_table.csv").exists()
    assert (output_dir / "paper2_threshold_note.md").exists()
    payload = json.loads((output_dir / "paper2_acceptance_snapshot.json").read_text(encoding="utf-8"))
    assert payload["freeze_identifier"] == "freeze-001"
    assert config_path.read_text(encoding="utf-8") == before


def test_build_paper2_threshold_note_cli_supports_dry_run(tmp_path) -> None:
    freeze_dir, analysis_dir = _fixture_dirs(tmp_path)

    completed = subprocess.run(
        [
            sys.executable,
            "-m",
            "myopia_twin.cli.build_paper2_threshold_note",
            str(freeze_dir),
            str(analysis_dir),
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
    assert payload["freeze_identifier"] == "freeze-001"
