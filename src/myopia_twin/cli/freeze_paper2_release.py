from __future__ import annotations

import argparse
import json
from pathlib import Path

from myopia_twin.paper2.release_builder import build_paper2_release


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Build a deterministic, self-contained Paper 2 governance release package from a validated collection root.",
    )
    parser.add_argument("--collection-root", required=True, help="Path to an assembled and validated Paper 2 collection root.")
    parser.add_argument("--output-release-dir", required=True, help="Directory where the release package will be written.")
    parser.add_argument("--force-overwrite", action="store_true", help="Overwrite an existing release directory.")
    parser.add_argument("--dry-run", action="store_true", help="Validate and print a release summary without writing files.")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        result = build_paper2_release(
            collection_root=Path(args.collection_root),
            output_release_dir=Path(args.output_release_dir),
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
                    "output_release_dir": str(result.output_release_dir),
                    "release_manifest_path": str(result.release_manifest_path),
                    "checksum_manifest_path": str(result.checksum_manifest_path),
                    "included_artifact_count": len(result.release_manifest_payload["included_artifacts"]),
                    "schema_inventory_count": len(result.release_manifest_payload["schema_inventory"]),
                    "release_id": result.release_manifest_payload["release_id"],
                },
                indent=2,
                ensure_ascii=False,
                sort_keys=True,
            )
        )
        return 0

    print(f"wrote {result.release_manifest_path}")
    print(f"wrote {result.checksum_manifest_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
