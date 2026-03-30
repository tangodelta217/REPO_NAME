from __future__ import annotations

import argparse
from dataclasses import asdict, is_dataclass
import json
from pathlib import Path
from typing import Any

from myopia_twin.inference.constrained_fit import fit_constrained_eye
from myopia_twin.io.patient_loader import build_constrained_fit_visits, load_patient_record
from myopia_twin.io.patient_schema import PatientSchemaValidationError, validate_patient_payload, load_patient_payload
from myopia_twin.io.regime_classifier import classify_patient_regimes
from myopia_twin.report.fit_report import build_set_valued_fit_result, determine_fit_report_status


def _json_ready(value: Any) -> Any:
    if hasattr(value, "isoformat"):
        return value.isoformat()
    if is_dataclass(value):
        return _json_ready(asdict(value))
    if isinstance(value, dict):
        return {key: _json_ready(item) for key, item in value.items()}
    if isinstance(value, tuple):
        return [_json_ready(item) for item in value]
    if isinstance(value, list):
        return [_json_ready(item) for item in value]
    return value


def _write_json(path: Path, payload: dict[str, object]) -> None:
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")


def _eye_result_payload(
    record,
    classification,
    beta_c_library: str,
    sigma_axial_length_mm: float,
    sigma_spherical_equivalent_D: float,
    coarse_grid_points: int,
    refine_grid_points: int,
) -> dict[str, object]:
    base = {
        "confidence_flags": list(classification.confidence_flags),
        "eye": classification.eye,
        "fit_support_preview": (
            None if classification.fit_support_preview is None else classification.to_json_dict()["fit_support_preview"]
        ),
        "inferable_parameters": list(classification.inferable_parameters),
        "regime": classification.regime,
        "status": "unsupported_for_individual_fit",
        "supported_for_individual_fit": classification.supported_for_individual_fit,
    }
    if not classification.supported_for_individual_fit:
        base["reason"] = classification.unsupported_reason
        return base

    history = record.eye_history(classification.eye)
    result = fit_constrained_eye(
        regime=classification.regime,
        visits=build_constrained_fit_visits(record, classification.eye),
        beta_c_library_key=beta_c_library,
        sigma_axial_length_mm=sigma_axial_length_mm,
        sigma_spherical_equivalent_D=sigma_spherical_equivalent_D,
        coarse_grid_points=coarse_grid_points,
        refine_grid_points=refine_grid_points,
    )
    set_fit = build_set_valued_fit_result(
        history,
        classification,
        beta_c_library_key=beta_c_library,
        coarse_grid_points=coarse_grid_points,
        refine_grid_points=refine_grid_points,
    )
    base["fit_result"] = _json_ready(result)
    base["fit_support_status"] = result.support_status
    base["set_valued_support_status"] = None if set_fit is None else set_fit.support_status
    base["status"] = determine_fit_report_status(
        classification=classification,
        fit_result=result,
        set_valued_fit_result=set_fit,
    )
    return base


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Validate a clinical longitudinal JSON record, classify its inference regime, and run the constrained fitter when supported.",
    )
    parser.add_argument("input_json", help="Path to a patient_longitudinal JSON file.")
    parser.add_argument("--output", help="Optional JSON output path. If omitted, JSON is printed to stdout.")
    parser.add_argument(
        "--beta-c-library",
        default="class_agnostic_default",
        choices=("class_agnostic_default", "weak_ranked_structural", "no_environment_effect"),
        help="Frozen beta_C sensitivity library used by the constrained fitter.",
    )
    parser.add_argument("--sigma-axial-length-mm", type=float, default=0.05, help="AL observation scale [mm].")
    parser.add_argument("--sigma-spherical-equivalent-D", type=float, default=0.50, help="SE observation scale [D].")
    parser.add_argument("--coarse-grid-points", type=int, default=9, help="Coarse deterministic grid resolution.")
    parser.add_argument("--refine-grid-points", type=int, default=7, help="Refined deterministic grid resolution.")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    input_path = Path(args.input_json)
    raw_payload = load_patient_payload(input_path)
    validation_report = validate_patient_payload(raw_payload)

    try:
        record = load_patient_record(input_path)
    except PatientSchemaValidationError:
        payload = {
            "input_path": str(input_path),
            "schema_validation": validation_report.to_json_dict(),
            "status": "invalid_schema",
        }
        if args.output:
            output_path = Path(args.output)
            output_path.parent.mkdir(parents=True, exist_ok=True)
            _write_json(output_path, payload)
            print(f"wrote {output_path}")
        else:
            print(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True))
        return 1

    classification = classify_patient_regimes(record)
    results_by_eye = {
        item.eye: _eye_result_payload(
            record=record,
            classification=item,
            beta_c_library=args.beta_c_library,
            sigma_axial_length_mm=args.sigma_axial_length_mm,
            sigma_spherical_equivalent_D=args.sigma_spherical_equivalent_D,
            coarse_grid_points=args.coarse_grid_points,
            refine_grid_points=args.refine_grid_points,
        )
        for item in classification.eyes
    }
    payload = {
        "frozen_parameters_note": "Population-level parameters and inference policy remain frozen per spec/MATH_MODEL_v1.md, spec/INFERENCE_SPEC_v1.md, and spec/POPULATION_LAYER_v1.md.",
        "input_path": str(input_path),
        "normalized_patient": record.to_json_dict(),
        "regime_classification": classification.to_json_dict(),
        "results_by_eye": results_by_eye,
        "schema_validation": validation_report.to_json_dict(),
        "status": "ok",
    }
    if args.output:
        output_path = Path(args.output)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        _write_json(output_path, payload)
        print(f"wrote {output_path}")
    else:
        print(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
