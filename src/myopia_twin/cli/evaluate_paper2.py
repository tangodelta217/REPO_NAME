from __future__ import annotations

import argparse
import json
from pathlib import Path

from myopia_twin.experiments.acceptance import (
    acceptance_report_markdown,
    build_manifest,
    build_regression_snapshot,
    evaluate_summaries_against_config,
    load_acceptance_config,
    load_identifiability_cli_output,
    run_acceptance_suite,
)


def _write_json(path: Path, payload: object) -> None:
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Evaluate Paper 2 synthetic experiments against versioned acceptance thresholds and regression snapshots.",
    )
    parser.add_argument(
        "--config",
        default="config/paper2_acceptance_v1.json",
        help="Acceptance configuration JSON.",
    )
    parser.add_argument(
        "--identifiability-json",
        help="Optional existing identifiability_results.json to evaluate. If omitted, experiments are run live from config.",
    )
    parser.add_argument(
        "--output-dir",
        default="artifacts/paper2_acceptance",
        help="Directory where evaluation artifacts are written.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    config = load_acceptance_config(args.config)
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    if args.identifiability_json:
        payload, summaries = load_identifiability_cli_output(args.identifiability_json)
        manifest = build_manifest(dict(payload["config"]))
        report = evaluate_summaries_against_config(summaries, manifest, config)
    else:
        report, summaries = run_acceptance_suite(config)

    regression_snapshot = build_regression_snapshot(report, config)
    report_json_path = output_dir / "paper2_acceptance_report.json"
    report_md_path = output_dir / "paper2_acceptance_report.md"
    snapshot_path = output_dir / "paper2_regression_snapshot.json"
    summaries_path = output_dir / "paper2_summaries_for_acceptance.json"

    _write_json(report_json_path, report.to_json_dict())
    report_md_path.write_text(acceptance_report_markdown(report), encoding="utf-8")
    _write_json(snapshot_path, regression_snapshot)
    _write_json(summaries_path, [item.to_row() for item in summaries])

    print(f"wrote {report_json_path}")
    print(f"wrote {report_md_path}")
    print(f"wrote {snapshot_path}")
    print(f"wrote {summaries_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
