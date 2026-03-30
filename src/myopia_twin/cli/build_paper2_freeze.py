from __future__ import annotations

import argparse
import json
from pathlib import Path

from myopia_twin.paper2.freeze_builder import build_paper2_freeze


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Build a deterministic Paper 2 freeze folder from canonical patient/QC/provenance artifacts.",
    )
    parser.add_argument("patient_longitudinal_json", help="Path to patient_longitudinal.json.")
    parser.add_argument("qc_summary_json", help="Path to qc_summary.json.")
    parser.add_argument("blocked_cases_json", help="Path to blocked_cases.json.")
    parser.add_argument("provenance_manifest_json", help="Path to provenance_manifest.json.")
    parser.add_argument(
        "--raw-manifest",
        action="append",
        required=True,
        help="Path to a raw bundle manifest JSON. Repeat for multiple manifests.",
    )
    parser.add_argument("--freeze-label", help="Optional human-readable freeze label.")
    parser.add_argument("--output-dir", default="artifacts/paper2_freeze", help="Directory where freeze artifacts are written.")
    parser.add_argument("--dry-run", action="store_true", help="Validate and build in memory without writing files.")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    outputs = build_paper2_freeze(
        patient_longitudinal_path=args.patient_longitudinal_json,
        qc_summary_path=args.qc_summary_json,
        blocked_cases_path=args.blocked_cases_json,
        provenance_manifest_path=args.provenance_manifest_json,
        raw_manifest_paths=tuple(args.raw_manifest),
        freeze_label=args.freeze_label,
        dry_run=args.dry_run,
    )

    if args.dry_run:
        summary = {
            "analysis_population_rows": outputs.freeze_manifest["counts"]["analysis_population_rows"],
            "exclusion_log_rows": outputs.freeze_manifest["counts"]["exclusion_log_rows"],
            "freeze_label": args.freeze_label,
            "patient_id": outputs.freeze_manifest["patient_id"],
            "status": "dry_run_ok",
        }
        print(json.dumps(summary, indent=2, ensure_ascii=False, sort_keys=True))
        return 0

    output_dir = Path(args.output_dir)
    outputs.write_output_dir(output_dir)
    for name in (
        "adjudication_table.csv",
        "analysis_population_table.csv",
        "exclusion_log.csv",
        "freeze_manifest.json",
    ):
        print(f"wrote {output_dir / name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
