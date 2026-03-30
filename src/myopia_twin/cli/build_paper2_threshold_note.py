from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

from myopia_twin.paper2.acceptance_snapshot import build_acceptance_snapshot
from myopia_twin.report.paper2_threshold_note import build_paper2_threshold_note


def _default_config_path() -> Path:
    return Path(__file__).resolve().parents[3] / "config" / "paper2_acceptance_v1.json"


def _bundle_root(base_dir: Path, bundle_dirname: str, sentinel_filename: str) -> Path:
    candidate = base_dir / bundle_dirname
    if candidate.exists():
        return candidate
    if (base_dir / sentinel_filename).exists():
        return base_dir
    return candidate


def _write_json(path: Path, payload: dict[str, object]) -> None:
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")


def _write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    fieldnames = list(rows[0].keys())
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Build a governance-only Paper 2 acceptance snapshot and threshold note from freeze and analysis artifacts.",
    )
    parser.add_argument("freeze_dir", help="Path to the Paper 2 freeze directory.")
    parser.add_argument("analysis_dir", help="Path to the Paper 2 analysis directory.")
    parser.add_argument("--config-path", default=str(_default_config_path()), help="Optional acceptance config path.")
    parser.add_argument("--output-dir", default="artifacts/paper2_threshold_note", help="Directory where outputs are written.")
    parser.add_argument("--dry-run", action="store_true", help="Compute in memory and print a short JSON summary without writing files.")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    freeze_dir = Path(args.freeze_dir)
    analysis_dir = Path(args.analysis_dir)
    analysis_bundle_root = _bundle_root(analysis_dir, "analysis_bundle", "bootstrap_settings_manifest.json")
    ranking_bundle_root = _bundle_root(analysis_dir, "ranking_bundle", "treatment_provenance_manifest.json")
    synthetic_recovery_bundle_root = _bundle_root(
        analysis_dir,
        "synthetic_recovery_bundle",
        "replay_design_manifest.json",
    )
    snapshot = build_acceptance_snapshot(
        freeze_manifest_path=freeze_dir / "freeze_manifest.json",
        adjudication_table_path=freeze_dir / "adjudication_table.csv",
        analysis_population_table_path=freeze_dir / "analysis_population_table.csv",
        exclusion_log_path=freeze_dir / "exclusion_log.csv",
        bootstrap_settings_manifest_path=analysis_bundle_root / "bootstrap_settings_manifest.json",
        profile_likelihood_settings_manifest_path=analysis_bundle_root / "profile_likelihood_settings_manifest.json",
        al_forecast_metrics_path=analysis_bundle_root / "al_forecast_metrics.csv",
        se_forecast_metrics_path=analysis_bundle_root / "se_forecast_metrics.csv",
        low_confidence_summary_path=analysis_bundle_root / "low_confidence_summary.csv",
        identifiability_summary_path=analysis_bundle_root / "identifiability_summary.csv",
        ranking_stability_table_path=ranking_bundle_root / "ranking_stability_table.csv",
        ranking_block_reasons_path=ranking_bundle_root / "ranking_block_reasons.csv",
        treatment_provenance_manifest_path=ranking_bundle_root / "treatment_provenance_manifest.json",
        parameter_recovery_error_path=synthetic_recovery_bundle_root / "parameter_recovery_error.csv",
        synthetic_recovery_results_path=synthetic_recovery_bundle_root / "synthetic_recovery_results.csv",
        recovery_block_reasons_path=synthetic_recovery_bundle_root / "recovery_block_reasons.csv",
        replay_design_manifest_path=synthetic_recovery_bundle_root / "replay_design_manifest.json",
        synthetic_truth_manifest_path=synthetic_recovery_bundle_root / "synthetic_truth_manifest.json",
        config_path=args.config_path,
    )
    note = build_paper2_threshold_note(snapshot)
    if args.dry_run:
        payload = {
            "freeze_identifier": snapshot.freeze_identifier,
            "row_count": len(snapshot.rows),
            "status": "dry_run_ok",
            "status_counts": snapshot.status_counts,
        }
        print(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True))
        return 0

    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    snapshot_json_path = output_dir / "paper2_acceptance_snapshot.json"
    snapshot_csv_path = output_dir / "paper2_acceptance_table.csv"
    note_path = output_dir / "paper2_threshold_note.md"
    snapshot_payload = snapshot.to_json_dict()
    snapshot_rows = [item.to_row() for item in snapshot.rows]
    _write_json(snapshot_json_path, snapshot_payload)
    _write_csv(snapshot_csv_path, snapshot_rows)
    note_path.write_text(note, encoding="utf-8")
    print(f"wrote {snapshot_json_path}")
    print(f"wrote {snapshot_csv_path}")
    print(f"wrote {note_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
