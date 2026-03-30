from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess
import sys

from myopia_twin.paper2.artifact_contracts import (
    PAPER2_ACCEPTANCE_INPUT_MANIFEST_FILENAME,
    PAPER2_ACCEPTANCE_LINEAGE_MANIFEST_FILENAME,
)
from tests.test_paper2_acceptance_snapshot import (
    _analysis_bundle_dir,
    _fixture_dirs,
    _ranking_bundle_dir,
    _synthetic_recovery_bundle_dir,
)


def _cli_env() -> dict[str, str]:
    env = dict(os.environ)
    src_path = str(Path(__file__).resolve().parents[1] / "src")
    existing = env.get("PYTHONPATH")
    env["PYTHONPATH"] = src_path if not existing else f"{src_path}:{existing}"
    return env


def test_assemble_paper2_acceptance_input_cli_writes_manifest(tmp_path) -> None:
    _, analysis_dir = _fixture_dirs(tmp_path)
    manifest_path = analysis_dir / PAPER2_ACCEPTANCE_INPUT_MANIFEST_FILENAME
    lineage_path = analysis_dir / PAPER2_ACCEPTANCE_LINEAGE_MANIFEST_FILENAME
    manifest_path.unlink()
    lineage_path.unlink()

    completed = subprocess.run(
        [
            sys.executable,
            "-m",
            "myopia_twin.cli.assemble_paper2_acceptance_input",
            "--analysis-bundle",
            str(_analysis_bundle_dir(analysis_dir)),
            "--ranking-bundle",
            str(_ranking_bundle_dir(analysis_dir)),
            "--synthetic-recovery-bundle",
            str(_synthetic_recovery_bundle_dir(analysis_dir)),
            "--output-root",
            str(analysis_dir),
        ],
        check=False,
        capture_output=True,
        env=_cli_env(),
        text=True,
    )

    assert completed.returncode == 0, completed.stderr
    payload = json.loads(manifest_path.read_text(encoding="utf-8"))
    lineage_payload = json.loads(lineage_path.read_text(encoding="utf-8"))
    assert payload["collection_contract_id"] == "paper2.acceptance_input_collection.v1"
    assert lineage_payload["lineage_contract_id"] == "paper2.acceptance_lineage.v1"


def test_assemble_paper2_acceptance_input_cli_supports_dry_run_without_mutation(tmp_path) -> None:
    _, analysis_dir = _fixture_dirs(tmp_path)
    manifest_path = analysis_dir / PAPER2_ACCEPTANCE_INPUT_MANIFEST_FILENAME
    lineage_path = analysis_dir / PAPER2_ACCEPTANCE_LINEAGE_MANIFEST_FILENAME
    manifest_path.unlink()
    lineage_path.unlink()

    completed = subprocess.run(
        [
            sys.executable,
            "-m",
            "myopia_twin.cli.assemble_paper2_acceptance_input",
            "--analysis-bundle",
            str(_analysis_bundle_dir(analysis_dir)),
            "--ranking-bundle",
            str(_ranking_bundle_dir(analysis_dir)),
            "--synthetic-recovery-bundle",
            str(_synthetic_recovery_bundle_dir(analysis_dir)),
            "--output-root",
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
    assert "lineage_manifest_payload" in payload
    assert not manifest_path.exists()
    assert not lineage_path.exists()
