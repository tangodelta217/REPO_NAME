from __future__ import annotations

import argparse
import json
from pathlib import Path

from myopia_twin.paper2.cohort_freeze_builder import build_paper2_cohort_freeze


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Build a deterministic cohort-level Paper 2 freeze from multiple canonical patient bundles.",
    )
    source_group = parser.add_mutually_exclusive_group(required=True)
    source_group.add_argument("--input-dir", help="Directory containing one or more canonical bundle directories.")
    source_group.add_argument("--manifest-path", help="JSON/YAML manifest listing canonical bundles explicitly.")
    parser.add_argument("--freeze-label", help="Optional human-readable cohort freeze label.")
    parser.add_argument("--output-dir", default="artifacts/paper2_cohort_freeze", help="Directory where cohort freeze artifacts are written.")
    parser.add_argument("--dry-run", action="store_true", help="Validate and build in memory without writing files.")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    outputs = build_paper2_cohort_freeze(
        input_dir=args.input_dir,
        manifest_path=args.manifest_path,
        freeze_label=args.freeze_label,
        dry_run=args.dry_run,
    )
    if args.dry_run:
        summary = {
            "bundle_count": outputs.cohort_freeze_manifest["counts"]["bundle_count"],
            "cluster_count": outputs.cohort_freeze_manifest["counts"]["site_cluster_count"],
            "freeze_scope": outputs.cohort_freeze_manifest["freeze_scope"],
            "patient_count": outputs.cohort_freeze_manifest["counts"]["patient_count"],
            "status": "dry_run_ok",
        }
        print(json.dumps(summary, indent=2, ensure_ascii=False, sort_keys=True))
        return 0

    output_dir = Path(args.output_dir)
    outputs.write_output_dir(output_dir)
    for name in (
        "cohort_freeze_manifest.json",
        "patient_index.csv",
        "cluster_manifest.csv",
        "cohort_adjudication_table.csv",
        "cohort_analysis_population_table.csv",
        "cohort_exclusion_log.csv",
        "cohort_denominator_summary.csv",
    ):
        print(f"wrote {output_dir / name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
