from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

from myopia_twin.analysis.transportability import (
    heterogeneity_fieldnames,
    run_transportability_analysis,
    validation_table_fieldnames,
)
from myopia_twin.paper2.validation_splits import fold_index_fieldnames
from myopia_twin.report.paper2_transportability_report import build_paper2_transportability_report


def _write_json(path: Path, payload: dict[str, object]) -> None:
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")


def _write_csv(path: Path, rows: list[dict[str, object]], fieldnames: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Run temporal validation and IECV transportability summaries on a cohort Paper 2 freeze.",
    )
    parser.add_argument("cohort_freeze_dir", help="Path to a cohort freeze directory.")
    parser.add_argument("--output-dir", default="artifacts/paper2_transportability", help="Directory where outputs are written.")
    parser.add_argument("--split-policy", choices=("temporal", "iecv", "both"), default="both")
    parser.add_argument("--min-test-eye-series", type=int, default=1)
    parser.add_argument("--min-site-clusters", type=int, default=2)
    parser.add_argument("--dry-run", action="store_true")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    outputs = run_transportability_analysis(
        cohort_freeze_dir=args.cohort_freeze_dir,
        split_policy=args.split_policy,
        min_test_eye_series=args.min_test_eye_series,
        min_site_clusters=args.min_site_clusters,
    )
    manifest = outputs.validation_split_outputs.validation_split_manifest

    if args.dry_run:
        payload = {
            "cohort_freeze_identifier": manifest["cohort_freeze_identifier"],
            "fold_count": manifest["fold_counts"]["total"],
            "split_policy": manifest["split_policy"],
            "status": "dry_run_ok",
        }
        print(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True))
        return 0

    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    report = build_paper2_transportability_report(
        cohort_freeze_identifier=str(manifest["cohort_freeze_identifier"]),
        validation_split_manifest=manifest,
        fold_rows=list(outputs.validation_split_outputs.fold_rows),
        temporal_validation_rows=list(outputs.temporal_validation_rows),
        iecv_validation_rows=list(outputs.iecv_validation_rows),
        heterogeneity_summary_rows=list(outputs.heterogeneity_summary_rows),
    )
    _write_json(output_dir / "validation_split_manifest.json", manifest)
    _write_csv(
        output_dir / "fold_index.csv",
        list(outputs.validation_split_outputs.fold_rows),
        fold_index_fieldnames(),
    )
    _write_csv(
        output_dir / "temporal_validation_table.csv",
        list(outputs.temporal_validation_rows),
        validation_table_fieldnames(),
    )
    _write_csv(
        output_dir / "iecv_validation_table.csv",
        list(outputs.iecv_validation_rows),
        validation_table_fieldnames(),
    )
    _write_csv(
        output_dir / "heterogeneity_summary.csv",
        list(outputs.heterogeneity_summary_rows),
        heterogeneity_fieldnames(),
    )
    (output_dir / "transportability_report.md").write_text(report, encoding="utf-8")

    for name in (
        "validation_split_manifest.json",
        "fold_index.csv",
        "temporal_validation_table.csv",
        "iecv_validation_table.csv",
        "heterogeneity_summary.csv",
        "transportability_report.md",
    ):
        print(f"wrote {output_dir / name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
