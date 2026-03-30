from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess
import sys

import pytest

from myopia_twin.governance.release_runner import (
    BLOCKED_EXIT_CODE,
    PASS_EXIT_CODE,
    render_release_gate_human_summary,
    run_local_release_gate_check,
)
from myopia_twin.paper2.release_bundle import build_paper2_release_bundle


def _cli_env() -> dict[str, str]:
    env = dict(os.environ)
    src_path = str(Path(__file__).resolve().parents[1] / "src")
    existing = env.get("PYTHONPATH")
    env["PYTHONPATH"] = src_path if not existing else f"{src_path}:{existing}"
    return env


def test_run_local_release_gate_check_passes_without_optional_paper2_bundle() -> None:
    result = run_local_release_gate_check()

    assert result["final_status"] == "pass"
    assert result["exit_code"] == PASS_EXIT_CODE
    assert any(item["check_id"] == "paper2_bundle_contract" and item["status"] == "skipped" for item in result["checks"])


def test_run_local_release_gate_check_validates_existing_paper2_bundle(tmp_path: Path) -> None:
    bundle_dir = tmp_path / "paper2-release-bundle"
    build_paper2_release_bundle(output_dir=bundle_dir, max_patients_per_regime=1)

    result = run_local_release_gate_check(
        paper2_bundle_dir=bundle_dir,
        require_paper2_bundle=True,
    )

    assert result["final_status"] == "pass"
    bundle_check = next(item for item in result["checks"] if item["check_id"] == "paper2_bundle_contract")
    assert bundle_check["status"] == "pass"


def test_run_local_release_gate_check_blocks_when_required_bundle_missing(tmp_path: Path) -> None:
    result = run_local_release_gate_check(
        paper2_bundle_dir=tmp_path / "missing-bundle",
        require_paper2_bundle=True,
    )

    assert result["final_status"] == "blocked"
    assert result["exit_code"] == BLOCKED_EXIT_CODE


def test_render_release_gate_human_summary_mentions_non_pass_checks() -> None:
    result = run_local_release_gate_check()
    text = render_release_gate_human_summary(result)

    assert "release_gate_runner_status=pass" in text
    assert "paper2_bundle_contract" in text


def test_check_release_posture_cli_emits_json_and_returns_pass(tmp_path: Path) -> None:
    json_output = tmp_path / "release-gate-check.json"
    completed = subprocess.run(
        [
            sys.executable,
            "-m",
            "myopia_twin.cli.check_release_posture",
            "--json-output",
            str(json_output),
        ],
        check=False,
        capture_output=True,
        env=_cli_env(),
        text=True,
    )

    assert completed.returncode == PASS_EXIT_CODE, completed.stderr
    payload = json.loads(completed.stdout)
    assert payload["final_status"] == "pass"
    assert json.loads(json_output.read_text(encoding="utf-8"))["contract_version"] == "release-gate-runner-v1"


def test_check_release_posture_cli_blocks_for_missing_required_bundle(tmp_path: Path) -> None:
    completed = subprocess.run(
        [
            sys.executable,
            "-m",
            "myopia_twin.cli.check_release_posture",
            "--paper2-bundle-dir",
            str(tmp_path / "missing-bundle"),
            "--require-paper2-bundle",
        ],
        check=False,
        capture_output=True,
        env=_cli_env(),
        text=True,
    )

    assert completed.returncode == BLOCKED_EXIT_CODE
    payload = json.loads(completed.stdout)
    assert payload["final_status"] == "blocked"


def test_shell_runner_script_invokes_cli(tmp_path: Path) -> None:
    script_path = Path(__file__).resolve().parents[1] / "scripts" / "run_release_gate_check.sh"
    completed = subprocess.run(
        [str(script_path), "--json-output", str(tmp_path / "runner.json")],
        check=False,
        capture_output=True,
        env=_cli_env(),
        text=True,
    )

    assert completed.returncode == PASS_EXIT_CODE, completed.stderr
    payload = json.loads(completed.stdout)
    assert payload["final_status"] == "pass"


def test_release_posture_contract_marks_bundle_hardening_complete() -> None:
    payload = json.loads(
        (Path(__file__).resolve().parents[1] / "data" / "contracts" / "release_posture_status_v1.json").read_text(
            encoding="utf-8"
        )
    )
    assert payload["paper2_release_bundle_status"] == "governed_bundle_present_contract_hardened"
