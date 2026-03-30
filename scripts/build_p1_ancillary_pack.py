from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import shutil
from typing import Any


REPO_ROOT = Path(__file__).resolve().parents[1]
INDEX_PATH = REPO_ROOT / "data" / "contracts" / "p1_artifact_index_v1.json"
DEFAULT_OUTPUT_DIR = REPO_ROOT / "release" / "p1_ancillary_pack"
MANIFEST_FILENAME = "p1_ancillary_manifest.json"


def _read_json(path: Path) -> dict[str, Any]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError(f"json_payload_invalid:not_object:{path}")
    return payload


def _utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def build_p1_artifact_index() -> dict[str, Any]:
    return _read_json(INDEX_PATH)


def build_p1_ancillary_pack(output_dir: str | Path = DEFAULT_OUTPUT_DIR) -> Path:
    index = build_p1_artifact_index()
    target_dir = Path(output_dir)
    if target_dir.exists():
        shutil.rmtree(target_dir)
    contents_dir = target_dir / "contents"
    contents_dir.mkdir(parents=True, exist_ok=True)

    copied: list[dict[str, object]] = []
    for entry in index["included_artifacts"]:
        source_relative = Path(str(entry["path"]))
        source_path = REPO_ROOT / source_relative
        if not source_path.exists():
            raise FileNotFoundError(f"p1_ancillary_missing_source:{source_relative}")
        destination = contents_dir / source_relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source_path, destination)
        copied.append(
            {
                "artifact_id": entry["artifact_id"],
                "category": entry["category"],
                "source_path": str(source_relative),
                "copied_to": str(destination.relative_to(target_dir)),
            }
        )

    manifest = {
        "contract_version": "p1-ancillary-manifest-v1",
        "built_at": _utc_now(),
        "paper_id": index["paper_id"],
        "pack_purpose": index["pack_purpose"],
        "source_index_path": "data/contracts/p1_artifact_index_v1.json",
        "included_artifact_count": len(index["included_artifacts"]),
        "excluded_artifact_count": len(index["excluded_artifacts"]),
        "copied_artifacts": copied,
        "excluded_artifacts": list(index["excluded_artifacts"]),
        "blocked_claims": list(index["blocked_claims"]),
        "research_boundary": list(index["research_boundary"]),
    }
    manifest_path = target_dir / MANIFEST_FILENAME
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return manifest_path


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build the reproducible Paper 1 ancillary companion pack."
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=DEFAULT_OUTPUT_DIR,
        help="Directory where the ancillary pack will be written.",
    )
    args = parser.parse_args()

    manifest_path = build_p1_ancillary_pack(args.output_dir)
    print(
        json.dumps(
            {
                "index_path": "data/contracts/p1_artifact_index_v1.json",
                "manifest_path": str(manifest_path),
                "output_dir": str(args.output_dir),
            },
            ensure_ascii=False,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
