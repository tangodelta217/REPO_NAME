from __future__ import annotations

import argparse
import json
from pathlib import Path

from myopia_twin.io.pilot_bundle_builder import build_patient_longitudinal_bundle


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Build a canonical patient_longitudinal payload and QC/provenance outputs from a raw pilot bundle.",
    )
    parser.add_argument("bundle_dir", help="Path to the raw pilot bundle directory.")
    parser.add_argument(
        "--output-dir",
        default="artifacts/build_patient_longitudinal",
        help="Directory where patient_longitudinal.json, qc_summary.json, blocked_cases.json, and provenance_manifest.json are written.",
    )
    parser.add_argument(
        "--patient-id",
        help="Optional patient selector. Accepts either patient_id or study_subject_id when the bundle contains more than one subject.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Validate and build in memory without writing files; emit a short JSON summary to stdout.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    outputs = build_patient_longitudinal_bundle(
        args.bundle_dir,
        patient_id=args.patient_id,
        dry_run=args.dry_run,
    )
    if args.dry_run:
        payload = {
            "blocked_visit_count": outputs.blocked_cases["summary"]["blocked_visit_count"],
            "bundle_status": outputs.provenance_manifest["bundle_status"],
            "canonical_fit_ready_for_any_eye": outputs.qc_summary["canonical_fit_ready_for_any_eye"],
            "output_files": [
                "patient_longitudinal.json",
                "qc_summary.json",
                "blocked_cases.json",
                "provenance_manifest.json",
            ],
            "patient_id": outputs.patient_longitudinal["patient_id"],
            "status": "dry_run_ok",
            "visit_count": outputs.qc_summary["summary"]["visit_count"],
        }
        print(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True))
        return 0

    output_dir = Path(args.output_dir)
    outputs.write_output_dir(output_dir)
    for name in (
        "patient_longitudinal.json",
        "qc_summary.json",
        "blocked_cases.json",
        "provenance_manifest.json",
    ):
        print(f"wrote {output_dir / name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
