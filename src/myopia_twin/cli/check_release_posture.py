from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

from myopia_twin.governance.release_runner import (
    exit_code_for_release_gate_status,
    render_release_gate_human_summary,
    run_local_release_gate_check,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Run the local-first deterministic release posture and release-gate check.",
    )
    parser.add_argument(
        "--paper2-bundle-dir",
        default=None,
        help="Optional path to a governed Paper 2 release bundle root to validate if present.",
    )
    parser.add_argument(
        "--require-paper2-bundle",
        action="store_true",
        help="Fail blocked if the provided or default Paper 2 bundle directory is missing.",
    )
    parser.add_argument(
        "--json-output",
        default=None,
        help="Optional path where the machine-readable JSON result will also be written.",
    )
    parser.add_argument(
        "--human-to-stdout",
        action="store_true",
        help="Print the short human summary to stdout instead of stderr.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        result = run_local_release_gate_check(
            paper2_bundle_dir=args.paper2_bundle_dir,
            require_paper2_bundle=args.require_paper2_bundle,
        )
    except Exception as exc:
        error_payload = {
            "contract_version": "release-gate-runner-v1",
            "final_status": "error",
            "exit_code": exit_code_for_release_gate_status("error"),
            "error": str(exc),
        }
        print(json.dumps(error_payload, indent=2, ensure_ascii=False, sort_keys=True))
        return error_payload["exit_code"]

    if args.json_output:
        output_path = Path(args.json_output)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(json.dumps(result, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")

    print(json.dumps(result, indent=2, ensure_ascii=False, sort_keys=True))
    human_stream = sys.stdout if args.human_to_stdout else sys.stderr
    human_stream.write(render_release_gate_human_summary(result) + "\n")
    return int(result["exit_code"])


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
