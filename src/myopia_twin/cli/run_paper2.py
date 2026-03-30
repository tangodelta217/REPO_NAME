from __future__ import annotations

import argparse
import csv
import json
from dataclasses import asdict
from pathlib import Path

from myopia_twin.experiments.identifiability import (
    ExperimentCell,
    build_paper2_matrix,
    run_identifiability_experiment_details,
    run_paper2_matrix,
)


def _write_json(path: Path, payload: object) -> None:
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n")


def _write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    if not rows:
        raise ValueError("cannot write CSV without rows")
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def _serializable_args(args: argparse.Namespace) -> dict[str, object]:
    return {
        key: value
        for key, value in vars(args).items()
        if key != "handler"
    }


def _identifiability_payload(args: argparse.Namespace) -> tuple[dict[str, object], list[dict[str, object]]]:
    summaries = run_paper2_matrix(
        cohort_size=args.cohort_size,
        seed=args.seed,
        forecast_visits=args.forecast_visits,
        visit_interval_months=args.visit_interval_months,
        beta_c_library_key=args.beta_c_library,
        measurement_noise_al_mm=args.measurement_noise_al_mm,
        measurement_noise_se_D=args.measurement_noise_se_D,
        measurement_noise_keratometry_D=args.measurement_noise_keratometry_D,
        grid_points=args.grid_points,
        horizon_months=args.horizon_months,
    )
    payload = {
        "mode": "identifiability",
        "frozen_parameters_note": "Population-level parameters remain frozen per spec/POPULATION_LAYER_v1.md.",
        "estimated_parameters_note": "Only child-level parameters allowed by each regime are fitted or held at nominal priors.",
        "matrix_size": len(build_paper2_matrix()),
        "config": _serializable_args(args),
        "summaries": [asdict(item) for item in summaries],
    }
    rows = [item.to_row() for item in summaries]
    return payload, rows


def _counterfactual_payload(args: argparse.Namespace) -> tuple[dict[str, object], list[dict[str, object]]]:
    cell = ExperimentCell(
        regime=args.regime,
        observed_visits=args.observed_visits,
        treatment_pattern=args.treatment_pattern,
        adherence_known=args.adherence_known,
    )
    summary, details = run_identifiability_experiment_details(
        cell=cell,
        cohort_size=args.cohort_size,
        seed=args.seed,
        forecast_visits=args.forecast_visits,
        visit_interval_months=args.visit_interval_months,
        beta_c_library_key=args.beta_c_library,
        measurement_noise_al_mm=args.measurement_noise_al_mm,
        measurement_noise_se_D=args.measurement_noise_se_D,
        measurement_noise_keratometry_D=args.measurement_noise_keratometry_D,
        grid_points=args.grid_points,
        horizon_months=args.horizon_months,
    )
    payload = {
        "mode": "counterfactual",
        "frozen_parameters_note": "Population-level parameters remain frozen per spec/POPULATION_LAYER_v1.md.",
        "estimated_parameters_note": "Counterfactuals alter only control vectors; child parameters stay fixed after fitting.",
        "config": _serializable_args(args),
        "summary": asdict(summary),
        "details": [asdict(item) for item in details],
    }
    rows = [
        {
            "patient_id": item.patient_id,
            "regime": item.regime,
            "observed_visits": item.observed_visits,
            "parameter_recovery_error": round(item.parameter_recovery_error, 6),
            "al_forecast_mae_mm": round(item.al_forecast_mae_mm, 6),
            "se_forecast_mae_D": round(item.se_forecast_mae_D, 6),
            "ranking_stability": round(item.ranking_stability, 6),
            "estimated_parameters": ",".join(item.estimated_parameters),
            "low_confidence_flags": ";".join(item.low_confidence_flags),
        }
        for item in details
    ]
    return payload, rows


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Run deterministic Paper 2 synthetic experiments for the myopia digital twin.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--output-dir", default="artifacts/paper2", help="Directory where JSON/CSV outputs are saved.")
    common.add_argument("--cohort-size", type=int, default=8, help="Number of synthetic patients.")
    common.add_argument("--seed", type=int, default=0, help="Random seed for reproducible cohorts.")
    common.add_argument("--forecast-visits", type=int, default=2, help="Number of holdout visits for forecast MAE.")
    common.add_argument("--visit-interval-months", type=int, default=1, help="Months between synthetic visits.")
    common.add_argument(
        "--beta-c-library",
        default="class_agnostic_default",
        choices=("class_agnostic_default", "weak_ranked_structural", "no_environment_effect"),
        help="Frozen beta_C sensitivity library used for the synthetic experiment.",
    )
    common.add_argument("--measurement-noise-al-mm", type=float, default=0.0, help="AL observation noise [mm].")
    common.add_argument("--measurement-noise-se-D", type=float, default=0.0, help="SE observation noise [D].")
    common.add_argument(
        "--measurement-noise-keratometry-D",
        type=float,
        default=0.0,
        help="Keratometry observation noise [D].",
    )
    common.add_argument("--grid-points", type=int, default=5, help="Grid resolution for deterministic fitting.")
    common.add_argument("--horizon-months", type=int, default=12, help="Counterfactual horizon in months.")

    identifiability = subparsers.add_parser(
        "identifiability",
        parents=[common],
        help="Run the full Paper 2 identifiability matrix.",
    )
    identifiability.set_defaults(handler=_identifiability_payload)

    counterfactual = subparsers.add_parser(
        "counterfactual",
        parents=[common],
        help="Run one counterfactual ranking experiment cell and export detailed results.",
    )
    counterfactual.add_argument("--regime", choices=("A", "B", "C", "D"), default="D")
    counterfactual.add_argument("--observed-visits", type=int, choices=(1, 2, 3, 4), default=4)
    counterfactual.add_argument("--treatment-pattern", choices=("stable", "switch"), default="switch")
    counterfactual.add_argument(
        "--adherence-known",
        action="store_true",
        help="Use known adherence in regime D. If omitted, adherence is treated as unknown.",
    )
    counterfactual.set_defaults(handler=_counterfactual_payload)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    payload, rows = args.handler(args)
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    json_path = output_dir / f"{args.command}_results.json"
    csv_path = output_dir / f"{args.command}_results.csv"
    _write_json(json_path, payload)
    _write_csv(csv_path, rows)
    print(f"wrote {json_path}")
    print(f"wrote {csv_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
