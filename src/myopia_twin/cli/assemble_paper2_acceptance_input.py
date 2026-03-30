from __future__ import annotations

import argparse
import json
from pathlib import Path

from myopia_twin.paper2.acceptance_input_assembler import assemble_paper2_acceptance_input


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Assemble a deterministic Paper 2 acceptance input root manifest from validated bundle roots.",
    )
    parser.add_argument("--analysis-bundle", required=True, help="Path to the validated analysis bundle root.")
    parser.add_argument("--ranking-bundle", required=True, help="Path to the validated ranking bundle root.")
    parser.add_argument(
        "--synthetic-recovery-bundle",
        required=True,
        help="Path to the validated synthetic recovery bundle root.",
    )
    parser.add_argument("--output-root", required=True, help="Collection root where the manifest will be written.")
    parser.add_argument("--force-overwrite", action="store_true", help="Overwrite an existing collection manifest.")
    parser.add_argument("--dry-run", action="store_true", help="Print the manifest payload without writing to disk.")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        result = assemble_paper2_acceptance_input(
            analysis_bundle=Path(args.analysis_bundle),
            ranking_bundle=Path(args.ranking_bundle),
            synthetic_recovery_bundle=Path(args.synthetic_recovery_bundle),
            output_root=Path(args.output_root),
            force_overwrite=args.force_overwrite,
            dry_run=args.dry_run,
        )
    except Exception as exc:
        parser.exit(1, f"error: {exc}\n")

    if args.dry_run:
        print(
            json.dumps(
                {
                    "status": "dry_run_ok",
                    "manifest_path": str(result.manifest_path),
                    "lineage_manifest_path": str(result.lineage_manifest_path),
                    "bundle_slots": [item["bundle_slot"] for item in result.manifest_payload["bundles"]],
                    "manifest_payload": result.manifest_payload,
                    "lineage_manifest_payload": result.lineage_manifest_payload,
                },
                indent=2,
                ensure_ascii=False,
                sort_keys=True,
            )
        )
        return 0

    print(f"wrote {result.manifest_path}")
    print(f"wrote {result.lineage_manifest_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
