from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

from myopia_twin.paper2.release_bundle import build_paper2_release_bundle


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Build a governed, reproducible Paper 2 synthetic release bundle.",
    )
    parser.add_argument(
        "--output-dir",
        default="results/paper2/release_bundle",
        help="Directory where the release bundle is written.",
    )
    parser.add_argument("--stress-seed", type=int, default=2026, help="Seed for the stress-test cohort.")
    parser.add_argument("--happy-seed", type=int, default=303, help="Seed for the happy-path demo cohort.")
    parser.add_argument(
        "--max-patients-per-regime",
        type=int,
        default=None,
        help="Optional cap for stress-oriented slice runs. Useful for smoke tests.",
    )
    parser.add_argument("--dry-run", action="store_true", help="Print the planned bundle structure without writing it.")
    parser.add_argument("--force-overwrite", action="store_true", help="Overwrite an existing output directory.")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    result = build_paper2_release_bundle(
        output_dir=args.output_dir,
        stress_seed=args.stress_seed,
        happy_seed=args.happy_seed,
        max_patients_per_regime=args.max_patients_per_regime,
        dry_run=args.dry_run,
        force_overwrite=args.force_overwrite,
    )

    if args.dry_run:
        print(json.dumps(result.release_manifest_payload, indent=2, ensure_ascii=False, sort_keys=True))
        return 0

    for artifact in result.artifacts:
        print(f"wrote {artifact.bundle_dir}")
        print(f"wrote {artifact.manifest_path}")
    print(f"wrote {result.summary_path}")
    print(f"wrote {result.checksums_path}")
    print(f"wrote {result.release_manifest_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
