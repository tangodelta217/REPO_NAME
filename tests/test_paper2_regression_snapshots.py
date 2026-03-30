import json
from pathlib import Path

from myopia_twin.experiments.acceptance import load_acceptance_config, run_regression_snapshot_suite


def test_paper2_regression_snapshot_matches_golden_output() -> None:
    config = load_acceptance_config()

    snapshot = run_regression_snapshot_suite(config)
    golden = json.loads(
        Path("tests/golden/paper2_regression_snapshot_v1.json").read_text(encoding="utf-8")
    )

    assert snapshot == golden
