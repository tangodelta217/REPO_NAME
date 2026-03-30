from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
import sys
import tempfile

from myopia_twin.analysis.parameter_recovery import (
    parameter_recovery_result_fieldnames,
    parameter_recovery_table_fieldnames,
    recovery_block_reason_fieldnames,
    run_parameter_recovery_analysis,
)
from myopia_twin.paper2.artifact_provenance import (
    file_sha256,
    make_input_artifact,
    make_upstream_manifest,
    write_artifact_bundle_provenance,
)
from myopia_twin.paper2.replay_design import build_replay_design
from myopia_twin.paper2.synthetic_replay import generate_synthetic_replay
from myopia_twin.report.paper2_recovery_report import build_paper2_recovery_report


def _write_json(path: Path, payload: dict[str, object]) -> None:
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")


def _write_csv(path: Path, rows: list[dict[str, object]], fieldnames: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Run pilot-informed synthetic replay and parameter recovery over a Paper 2 cohort freeze.",
    )
    parser.add_argument("cohort_freeze_dir", help="Path to a cohort freeze directory.")
    parser.add_argument("--output-dir", default="artifacts/paper2_synthetic_recovery", help="Directory where outputs are written.")
    parser.add_argument("--replicates", type=int, default=2)
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--dry-run", action="store_true")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    argv_items = list(argv) if argv is not None else sys.argv[1:]
    cohort_freeze_dir = Path(args.cohort_freeze_dir)
    design = build_replay_design(cohort_freeze_dir=cohort_freeze_dir)

    if args.dry_run:
        with tempfile.TemporaryDirectory(prefix="paper2-synthetic-recovery-dryrun-") as tmp_dir:
            synthetic = generate_synthetic_replay(
                replay_design=design,
                output_dir=tmp_dir,
                replicates=args.replicates,
                seed=args.seed,
            )
            synthetic.write_output_dir(tmp_dir)
            recovery_rows, table_rows, block_rows = run_parameter_recovery_analysis(synthetic_output_dir=tmp_dir)
            payload = {
                "cohort_freeze_identifier": design.cohort_freeze_identifier,
                "design_identifier": design.design_identifier,
                "replay_template_count": len(design.templates),
                "synthetic_patient_count": len(synthetic.synthetic_patient_index_rows),
                "evaluable_recovery_cases": sum(1 for row in recovery_rows if row["recovery_support_status"] == "evaluable"),
                "status": "dry_run_ok",
                "blocked_case_count": len(block_rows),
                "aggregate_row_count": len(table_rows),
            }
            print(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True))
        return 0

    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    design.write_output_dir(output_dir)
    synthetic = generate_synthetic_replay(
        replay_design=design,
        output_dir=output_dir,
        replicates=args.replicates,
        seed=args.seed,
    )
    synthetic.write_output_dir(output_dir)
    recovery_rows, table_rows, block_rows = run_parameter_recovery_analysis(synthetic_output_dir=output_dir)

    cohort_manifest = json.loads((cohort_freeze_dir / "cohort_freeze_manifest.json").read_text(encoding="utf-8"))
    report = build_paper2_recovery_report(
        cohort_freeze_identifier=str(
            cohort_manifest.get("freeze_label") or cohort_manifest.get("freeze_scope") or cohort_freeze_dir.name
        ),
        replay_design_manifest=design.replay_design_manifest,
        synthetic_truth_manifest=synthetic.synthetic_truth_manifest,
        synthetic_recovery_rows=list(recovery_rows),
        parameter_recovery_rows=list(table_rows),
        recovery_block_rows=list(block_rows),
    )

    _write_csv(
        output_dir / "synthetic_recovery_results.csv",
        list(recovery_rows),
        parameter_recovery_result_fieldnames(),
    )
    _write_csv(
        output_dir / "parameter_recovery_error.csv",
        list(table_rows),
        parameter_recovery_table_fieldnames(),
    )
    _write_csv(
        output_dir / "recovery_block_reasons.csv",
        list(block_rows),
        recovery_block_reason_fieldnames(),
    )
    (output_dir / "paper2_recovery_report.md").write_text(report, encoding="utf-8")
    cohort_manifest_path = cohort_freeze_dir / "cohort_freeze_manifest.json"
    provenance_path = write_artifact_bundle_provenance(
        bundle_kind="paper2_synthetic_recovery_bundle",
        producer_id="myopia_twin.cli.run_paper2_synthetic_recovery",
        entrypoint="python -m myopia_twin.cli.run_paper2_synthetic_recovery",
        argv=argv_items,
        output_root=output_dir,
        parameter_payload={
            "cohort_freeze_identifier": design.cohort_freeze_identifier,
            "design_identifier": design.design_identifier,
            "replicates": args.replicates,
            "seed": args.seed,
        },
        input_artifacts=[
            make_input_artifact(
                artifact_kind="cohort_freeze_manifest",
                role="synthetic_recovery_cohort_freeze_manifest",
                required=True,
                logical_id=cohort_manifest_path.name,
                sha256_hex=file_sha256(cohort_manifest_path),
            )
        ],
        output_artifact_specs=[
            ("replay_design_manifest", "replay_design_manifest.json"),
            ("synthetic_truth_manifest", "synthetic_truth_manifest.json"),
            ("synthetic_recovery_results", "synthetic_recovery_results.csv"),
            ("parameter_recovery_error", "parameter_recovery_error.csv"),
            ("recovery_block_reasons", "recovery_block_reasons.csv"),
        ],
        upstream_manifests=[
            make_upstream_manifest(
                artifact_kind="cohort_freeze_manifest",
                logical_id=str(
                    cohort_manifest.get("freeze_label") or cohort_manifest.get("freeze_scope") or cohort_freeze_dir.name
                ),
                contract_version=str(cohort_manifest.get("contract_version") or ""),
                relative_path=cohort_manifest_path.name,
            )
        ],
        source_root=Path.cwd(),
    )

    for name in (
        "replay_design_manifest.json",
        "replay_design_cells.csv",
        "synthetic_truth_manifest.json",
        "synthetic_patient_index.csv",
        "synthetic_generation_log.csv",
        "synthetic_recovery_results.csv",
        "parameter_recovery_error.csv",
        "recovery_block_reasons.csv",
        "paper2_recovery_report.md",
        provenance_path.name,
    ):
        print(f"wrote {output_dir / name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
