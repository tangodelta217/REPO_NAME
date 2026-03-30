from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess
import sys

from myopia_twin.paper2.release_bundle import (
    BUNDLE_ARTIFACT_MANIFEST_FILENAME,
    HAPPY_PATH_DEMO_BUNDLE_NAME,
    PAPER2_RELEASE_BUNDLE_CHECKSUMS_FILENAME,
    PAPER2_RELEASE_BUNDLE_MANIFEST_FILENAME,
    PAPER2_RELEASE_BUNDLE_SUMMARY_FILENAME,
    STRESS_TEST_BUNDLE_NAME,
    build_paper2_release_bundle,
)


def _cli_env() -> dict[str, str]:
    env = dict(os.environ)
    src_path = str(Path(__file__).resolve().parents[1] / "src")
    existing = env.get("PYTHONPATH")
    env["PYTHONPATH"] = src_path if not existing else f"{src_path}:{existing}"
    return env


def test_build_paper2_release_bundle_dry_run_reports_two_governed_bundles() -> None:
    result = build_paper2_release_bundle(output_dir="/tmp/not_written", dry_run=True)

    assert result.dry_run is True
    payload = result.release_manifest_payload
    assert payload["status"] == "dry_run_ok"
    assert [item["bundle_name"] for item in payload["bundles"]] == [
        STRESS_TEST_BUNDLE_NAME,
        HAPPY_PATH_DEMO_BUNDLE_NAME,
    ]


def test_build_paper2_release_bundle_writes_manifests_and_checksums(tmp_path: Path) -> None:
    result = build_paper2_release_bundle(
        output_dir=tmp_path / "paper2-release-bundle",
        max_patients_per_regime=1,
    )

    root = result.output_dir
    assert (root / PAPER2_RELEASE_BUNDLE_MANIFEST_FILENAME).exists()
    assert (root / PAPER2_RELEASE_BUNDLE_SUMMARY_FILENAME).exists()
    assert (root / PAPER2_RELEASE_BUNDLE_CHECKSUMS_FILENAME).exists()
    assert (root / STRESS_TEST_BUNDLE_NAME / BUNDLE_ARTIFACT_MANIFEST_FILENAME).exists()
    assert (root / HAPPY_PATH_DEMO_BUNDLE_NAME / BUNDLE_ARTIFACT_MANIFEST_FILENAME).exists()
    assert (root / STRESS_TEST_BUNDLE_NAME / "benchmark" / "paper2_benchmark_manifest.json").exists()
    assert (root / HAPPY_PATH_DEMO_BUNDLE_NAME / "cohort" / "synthetic_dataset_summary.json").exists()


def test_happy_path_demo_bundle_is_not_all_blocked(tmp_path: Path) -> None:
    result = build_paper2_release_bundle(
        output_dir=tmp_path / "paper2-release-bundle",
        max_patients_per_regime=1,
    )
    happy_manifest = next(
        item.manifest_payload
        for item in result.artifacts
        if item.bundle_name == HAPPY_PATH_DEMO_BUNDLE_NAME
    )

    support_counts = happy_manifest["support_summary"]["observed_visit_support_counts"]
    evaluation_counts = happy_manifest["abstention_summary"]["evaluation_status_counts"]

    assert support_counts.get("supported", 0) > 0
    assert support_counts.get("blocked", 0) < sum(support_counts.values())
    assert evaluation_counts.get("evaluable", 0) + evaluation_counts.get("gray_zone", 0) > 0


def test_run_paper2_release_bundle_cli_writes_bundle(tmp_path: Path) -> None:
    output_dir = tmp_path / "paper2-release-bundle"
    completed = subprocess.run(
        [
            sys.executable,
            "-m",
            "myopia_twin.cli.run_paper2_release_bundle",
            "--output-dir",
            str(output_dir),
            "--max-patients-per-regime",
            "1",
        ],
        check=False,
        capture_output=True,
        env=_cli_env(),
        text=True,
    )

    assert completed.returncode == 0, completed.stderr
    payload = json.loads((output_dir / PAPER2_RELEASE_BUNDLE_MANIFEST_FILENAME).read_text(encoding="utf-8"))
    assert payload["bundles"][0]["bundle_name"] == STRESS_TEST_BUNDLE_NAME
    assert payload["bundles"][1]["bundle_name"] == HAPPY_PATH_DEMO_BUNDLE_NAME
