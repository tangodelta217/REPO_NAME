from __future__ import annotations

import argparse
import csv
from pathlib import Path
import json

from myopia_twin.inference.constrained_fit import fit_constrained_eye
from myopia_twin.io.patient_loader import load_patient_record
from myopia_twin.io.patient_schema import PatientSchemaValidationError, load_patient_payload, validate_patient_payload
from myopia_twin.io.regime_classifier import classify_patient_regimes
from myopia_twin.report.fit_report import (
    admissible_set_audit_fieldnames,
    admissible_set_audit_rows,
    build_fit_report,
    build_set_valued_fit_result,
    render_fit_report_markdown,
)
from myopia_twin.reporting.output_contract import build_counterfactual_output_contract
from myopia_twin.reporting.render_markdown import render_counterfactual_output_markdown


def _write_json(path: Path, payload: dict[str, object]) -> None:
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")


def _write_markdown(path: Path, content: str) -> None:
    path.write_text(content, encoding="utf-8")


def _write_csv(path: Path, rows: tuple[dict[str, object], ...], fieldnames: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Emit canonical JSON and Markdown reports for constrained fit and counterfactual outputs.",
    )
    parser.add_argument("input_json", help="Path to a patient_longitudinal JSON file.")
    parser.add_argument("--output-dir", default="artifacts/report_patient", help="Directory where reports are written.")
    parser.add_argument(
        "--beta-c-library",
        default="class_agnostic_default",
        choices=("class_agnostic_default", "weak_ranked_structural", "no_environment_effect"),
        help="Frozen beta_C sensitivity library used by fitting and reporting.",
    )
    parser.add_argument("--sigma-axial-length-mm", type=float, default=0.05, help="AL observation scale [mm].")
    parser.add_argument("--sigma-spherical-equivalent-D", type=float, default=0.50, help="SE observation scale [D].")
    parser.add_argument("--coarse-grid-points", type=int, default=9, help="Coarse deterministic grid resolution.")
    parser.add_argument("--refine-grid-points", type=int, default=7, help="Refined deterministic grid resolution.")
    parser.add_argument(
        "--counterfactual-horizon-months",
        type=int,
        default=12,
        help="Counterfactual horizon in months for report generation.",
    )
    parser.add_argument(
        "--admissible-objective-gap-ratio",
        type=float,
        default=0.05,
        help="Relative objective gap used to summarize the finite admissible parameter set.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    input_path = Path(args.input_json)
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    raw_payload = load_patient_payload(input_path)
    validation_report = validate_patient_payload(raw_payload)
    try:
        record = load_patient_record(input_path)
    except PatientSchemaValidationError:
        invalid_payload = {
            "input_path": str(input_path),
            "schema_validation": validation_report.to_json_dict(),
            "status": "invalid_schema",
        }
        invalid_json = output_dir / "invalid_schema.json"
        invalid_md = output_dir / "invalid_schema.md"
        _write_json(invalid_json, invalid_payload)
        _write_markdown(
            invalid_md,
            "# Invalid Schema\n\n- status: `invalid_schema`\n"
            f"- input_path: `{input_path}`\n"
            f"- error_count: `{validation_report.error_count}`\n",
        )
        print(f"wrote {invalid_json}")
        print(f"wrote {invalid_md}")
        return 1

    classification = classify_patient_regimes(record)
    for eye_classification in classification.eyes:
        eye = eye_classification.eye
        history = record.eye_history(eye)
        fit_result = None
        set_valued_fit_result = None
        if eye_classification.supported_for_individual_fit:
            fit_result = fit_constrained_eye(
                regime=eye_classification.regime,
                visits=tuple(item.to_constrained_fit_visit() for item in history),
                beta_c_library_key=args.beta_c_library,
                sigma_axial_length_mm=args.sigma_axial_length_mm,
                sigma_spherical_equivalent_D=args.sigma_spherical_equivalent_D,
                coarse_grid_points=args.coarse_grid_points,
                refine_grid_points=args.refine_grid_points,
            )
            set_valued_fit_result = build_set_valued_fit_result(
                history,
                eye_classification,
                beta_c_library_key=args.beta_c_library,
                coarse_grid_points=args.coarse_grid_points,
                refine_grid_points=args.refine_grid_points,
                objective_gap_ratio=args.admissible_objective_gap_ratio,
            )

        fit_report = build_fit_report(
            patient_id=record.patient_id,
            eye=eye,
            observed_history=history,
            classification=eye_classification,
            fit_result=fit_result,
            beta_c_library_key=args.beta_c_library,
            set_valued_fit_result=set_valued_fit_result,
            admissible_objective_gap_ratio=args.admissible_objective_gap_ratio,
        )
        counterfactual_report = build_counterfactual_output_contract(
            patient_id=record.patient_id,
            eye=eye,
            observed_history=history,
            classification=eye_classification,
            fit_result=fit_result,
            beta_c_library_key=args.beta_c_library,
            horizon_months=args.counterfactual_horizon_months,
            set_valued_fit_result=set_valued_fit_result,
            admissible_objective_gap_ratio=args.admissible_objective_gap_ratio,
        )

        fit_json_path = output_dir / f"fit_report_{eye}.json"
        fit_md_path = output_dir / f"fit_report_{eye}.md"
        counter_json_path = output_dir / f"counterfactual_report_{eye}.json"
        counter_md_path = output_dir / f"counterfactual_report_{eye}.md"
        admissible_csv_path = output_dir / f"admissible_set_audit_{eye}.csv"

        _write_json(fit_json_path, fit_report)
        _write_markdown(fit_md_path, render_fit_report_markdown(fit_report))
        _write_json(counter_json_path, counterfactual_report)
        _write_markdown(counter_md_path, render_counterfactual_output_markdown(counterfactual_report))
        _write_csv(
            admissible_csv_path,
            admissible_set_audit_rows(
                patient_id=record.patient_id,
                eye=eye,
                result=set_valued_fit_result,
            ),
            admissible_set_audit_fieldnames(),
        )

        print(f"wrote {fit_json_path}")
        print(f"wrote {fit_md_path}")
        print(f"wrote {counter_json_path}")
        print(f"wrote {counter_md_path}")
        print(f"wrote {admissible_csv_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
