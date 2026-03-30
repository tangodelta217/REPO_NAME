from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
import sys

from myopia_twin.analysis.ranking_stability import (
    ranking_block_reason_fieldnames,
    ranking_table_fieldnames,
    run_ranking_stability_analysis,
)
from myopia_twin.paper2.artifact_provenance import (
    file_sha256,
    make_input_artifact,
    make_upstream_manifest,
    write_artifact_bundle_provenance,
)
from myopia_twin.paper2.observed_treatment_replay import replay_window_fieldnames
from myopia_twin.report.paper2_ranking_report import build_paper2_ranking_report


def _load_json(path: Path) -> dict[str, object]:
    return json.loads(path.read_text(encoding="utf-8"))


def _load_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def _write_json(path: Path, payload: dict[str, object]) -> None:
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")


def _write_csv(path: Path, rows: list[dict[str, object]], fieldnames: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Build the Paper 2 treatment provenance, observed-treatment replay, and ranking evidence layer from a cohort freeze.",
    )
    parser.add_argument("cohort_freeze_dir", help="Path to a cohort freeze directory.")
    parser.add_argument("--output-dir", default="artifacts/paper2_ranking", help="Directory where outputs are written.")
    parser.add_argument("--min-replay-windows", type=int, default=1)
    parser.add_argument("--dry-run", action="store_true")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    argv_items = list(argv) if argv is not None else sys.argv[1:]
    cohort_freeze_dir = Path(args.cohort_freeze_dir)
    outputs = run_ranking_stability_analysis(
        cohort_freeze_dir=cohort_freeze_dir,
        min_replay_windows=args.min_replay_windows,
    )

    cohort_freeze_manifest = _load_json(cohort_freeze_dir / "cohort_freeze_manifest.json")
    cluster_manifest_rows = _load_csv(cohort_freeze_dir / "cluster_manifest.csv")
    cohort_freeze_identifier = str(
        cohort_freeze_manifest.get("freeze_label")
        or cohort_freeze_manifest.get("freeze_scope")
        or cohort_freeze_dir.name
    )

    if args.dry_run:
        payload = {
            "cohort_freeze_identifier": cohort_freeze_identifier,
            "evaluable_window_count": sum(
                1 for row in outputs.ranking_block_reason_rows if row["ranking_case_status"] == "evaluable"
            ),
            "replay_window_count": len(outputs.replay_window_rows),
            "status": "dry_run_ok",
        }
        print(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True))
        return 0

    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    report = build_paper2_ranking_report(
        cohort_freeze_identifier=cohort_freeze_identifier,
        cohort_freeze_manifest=cohort_freeze_manifest,
        cluster_manifest_rows=cluster_manifest_rows,
        treatment_provenance_manifest=outputs.treatment_provenance_manifest,
        replay_window_rows=list(outputs.replay_window_rows),
        ranking_table_rows=list(outputs.ranking_table_rows),
        ranking_block_reason_rows=list(outputs.ranking_block_reason_rows),
        min_replay_windows=args.min_replay_windows,
    )
    _write_json(output_dir / "treatment_provenance_manifest.json", outputs.treatment_provenance_manifest)
    _write_csv(
        output_dir / "observed_treatment_replay_windows.csv",
        list(outputs.replay_window_rows),
        replay_window_fieldnames(),
    )
    _write_csv(
        output_dir / "ranking_stability_table.csv",
        list(outputs.ranking_table_rows),
        ranking_table_fieldnames(),
    )
    _write_csv(
        output_dir / "ranking_block_reasons.csv",
        list(outputs.ranking_block_reason_rows),
        ranking_block_reason_fieldnames(),
    )
    (output_dir / "paper2_ranking_report.md").write_text(report, encoding="utf-8")
    cohort_manifest_path = cohort_freeze_dir / "cohort_freeze_manifest.json"
    cluster_manifest_path = cohort_freeze_dir / "cluster_manifest.csv"
    provenance_path = write_artifact_bundle_provenance(
        bundle_kind="paper2_ranking_bundle",
        producer_id="myopia_twin.cli.run_paper2_ranking",
        entrypoint="python -m myopia_twin.cli.run_paper2_ranking",
        argv=argv_items,
        output_root=output_dir,
        parameter_payload={
            "cohort_freeze_identifier": cohort_freeze_identifier,
            "min_replay_windows": args.min_replay_windows,
        },
        input_artifacts=[
            make_input_artifact(
                artifact_kind="cohort_freeze_manifest",
                role="ranking_cohort_freeze_manifest",
                required=True,
                logical_id=cohort_manifest_path.name,
                sha256_hex=file_sha256(cohort_manifest_path),
            ),
            make_input_artifact(
                artifact_kind="cluster_manifest",
                role="ranking_cluster_manifest",
                required=True,
                logical_id=cluster_manifest_path.name,
                sha256_hex=file_sha256(cluster_manifest_path),
            ),
        ],
        output_artifact_specs=[
            ("treatment_provenance_manifest", "treatment_provenance_manifest.json"),
            ("ranking_stability_table", "ranking_stability_table.csv"),
            ("ranking_block_reasons", "ranking_block_reasons.csv"),
        ],
        upstream_manifests=[
            make_upstream_manifest(
                artifact_kind="cohort_freeze_manifest",
                logical_id=cohort_freeze_identifier,
                contract_version=str(cohort_freeze_manifest.get("contract_version") or ""),
                relative_path=cohort_manifest_path.name,
            )
        ],
        source_root=Path.cwd(),
    )
    for name in (
        "treatment_provenance_manifest.json",
        "observed_treatment_replay_windows.csv",
        "ranking_stability_table.csv",
        "ranking_block_reasons.csv",
        "paper2_ranking_report.md",
        provenance_path.name,
    ):
        print(f"wrote {output_dir / name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
