from __future__ import annotations

import os
from pathlib import Path
import subprocess
import sys

from myopia_twin.paper2.release_builder import (
    PAPER2_RELEASE_CHECKSUMS_FILENAME,
    PAPER2_RELEASE_MANIFEST_FILENAME,
)
from tests.test_paper2_release_builder import _materialize_governance_outputs
from tests.test_paper2_acceptance_snapshot import _fixture_dirs


def _cli_env() -> dict[str, str]:
    env = dict(os.environ)
    src_path = str(Path(__file__).resolve().parents[1] / "src")
    existing = env.get("PYTHONPATH")
    env["PYTHONPATH"] = src_path if not existing else f"{src_path}:{existing}"
    return env


def test_freeze_paper2_release_cli_writes_release(tmp_path) -> None:
    freeze_dir, collection_root = _fixture_dirs(tmp_path)
    _materialize_governance_outputs(freeze_dir, collection_root)
    release_dir = tmp_path / "release"

    completed = subprocess.run(
        [
            sys.executable,
            "-m",
            "myopia_twin.cli.freeze_paper2_release",
            "--collection-root",
            str(collection_root),
            "--output-release-dir",
            str(release_dir),
        ],
        check=False,
        capture_output=True,
        env=_cli_env(),
        text=True,
    )

    assert completed.returncode == 0, completed.stderr
    assert (release_dir / PAPER2_RELEASE_MANIFEST_FILENAME).exists()
    assert (release_dir / PAPER2_RELEASE_CHECKSUMS_FILENAME).exists()


def test_freeze_paper2_release_cli_supports_dry_run(tmp_path) -> None:
    freeze_dir, collection_root = _fixture_dirs(tmp_path)
    _materialize_governance_outputs(freeze_dir, collection_root)
    release_dir = tmp_path / "release"

    completed = subprocess.run(
        [
            sys.executable,
            "-m",
            "myopia_twin.cli.freeze_paper2_release",
            "--collection-root",
            str(collection_root),
            "--output-release-dir",
            str(release_dir),
            "--dry-run",
        ],
        check=False,
        capture_output=True,
        env=_cli_env(),
        text=True,
    )

    assert completed.returncode == 0, completed.stderr
    assert '"status": "dry_run_ok"' in completed.stdout
    assert not release_dir.exists()
