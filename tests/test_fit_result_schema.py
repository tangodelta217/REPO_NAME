from __future__ import annotations

import json
from pathlib import Path

from jsonschema.validators import Draft7Validator

from myopia_twin.inference.constrained_fit import fit_constrained_eye
from myopia_twin.io.patient_loader import load_patient_record
from myopia_twin.io.regime_classifier import classify_patient_regimes
from myopia_twin.report.fit_report import build_fit_report


def _validator() -> Draft7Validator:
    schema = json.loads(
        Path("data/schemas/fit_result.schema.json").read_text(encoding="utf-8")
    )
    return Draft7Validator(schema)


def test_fit_report_matches_schema_for_supported_eye() -> None:
    record = load_patient_record("examples/patient_longitudinal_minimal.json")
    classification = classify_patient_regimes(record)
    eye_classification = classification.eyes[0]
    history = record.eye_history(eye_classification.eye)
    fit_result = fit_constrained_eye(
        regime=eye_classification.regime,
        visits=tuple(item.to_constrained_fit_visit() for item in history),
        coarse_grid_points=5,
        refine_grid_points=5,
    )

    report = build_fit_report(
        patient_id=record.patient_id,
        eye=eye_classification.eye,
        observed_history=history,
        classification=eye_classification,
        fit_result=fit_result,
    )

    errors = sorted(_validator().iter_errors(report), key=lambda item: item.message)
    assert not errors
    assert report["status"] == "low_confidence"
    assert report["fit_support_status"] == "supported"
    assert report["set_valued_support_status"] == "low_confidence"
    assert report["set_valued_fit_summary"] is not None
    assert report["set_valued_fit_summary"]["admissible_member_count"] >= 1


def test_fit_report_matches_schema_for_unsupported_eye() -> None:
    record = load_patient_record("examples/patient_longitudinal_minimal.json")
    classification = classify_patient_regimes(record)
    unsupported = type(classification.eyes[0])(
        eye="OD",
        regime="B",
        visit_count=1,
        supported_for_individual_fit=False,
        unsupported_reason="regime_b_without_axial_length",
        inferable_parameters=("refractive_offset_composite", "non_axial_disambiguation"),
        confidence_flags=("partial_axial_length_coverage",),
        fit_support_preview=None,
    )
    report = build_fit_report(
        patient_id=record.patient_id,
        eye="OD",
        observed_history=record.eye_history("OD"),
        classification=unsupported,
        fit_result=None,
    )

    errors = sorted(_validator().iter_errors(report), key=lambda item: item.message)
    assert not errors
    assert report["status"] == "unsupported_for_individual_fit"
    assert report["fit_support_status"] is None
    assert report["set_valued_support_status"] is None
    assert report["set_valued_fit_summary"] is None


def test_fit_report_marks_data_quality_blocked_when_regime_is_blocked_by_provenance() -> None:
    record = load_patient_record("examples/patient_longitudinal_smoke_abstain.json")
    classification = classify_patient_regimes(record)
    eye_classification = classification.eyes[0]

    report = build_fit_report(
        patient_id=record.patient_id,
        eye=eye_classification.eye,
        observed_history=record.eye_history(eye_classification.eye),
        classification=eye_classification,
        fit_result=None,
    )

    errors = sorted(_validator().iter_errors(report), key=lambda item: item.message)
    assert not errors
    assert report["status"] == "data_quality_blocked"
    assert report["unsupported_reason"] == "cycloplegia_incomplete"
