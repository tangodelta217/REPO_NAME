from __future__ import annotations

from myopia_twin.inference.constrained_fit import fit_constrained_eye
from myopia_twin.io.patient_loader import load_patient_record
from myopia_twin.io.regime_classifier import classify_patient_regimes
from myopia_twin.report.counterfactual_report import build_counterfactual_report
from myopia_twin.report.fit_report import build_fit_report


def test_supported_fit_and_counterfactual_reports_share_low_confidence_semantics() -> None:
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

    fit_report = build_fit_report(
        patient_id=record.patient_id,
        eye=eye_classification.eye,
        observed_history=history,
        classification=eye_classification,
        fit_result=fit_result,
    )
    counterfactual_report = build_counterfactual_report(
        patient_id=record.patient_id,
        eye=eye_classification.eye,
        observed_history=history,
        classification=eye_classification,
        fit_result=fit_result,
        horizon_months=6,
    )

    expected = sorted(set(eye_classification.confidence_flags).union(fit_result.low_confidence_reasons))

    assert fit_report["low_confidence_reasons"] == expected
    assert counterfactual_report["warnings_and_disclaimers"]["low_confidence_reasons"] == expected
    assert (
        fit_report["traceability"]["low_confidence_reasons"]
        == "src/myopia_twin/report/fit_report.py::combined_low_confidence_reasons"
    )
    assert (
        counterfactual_report["traceability"]["warnings_and_disclaimers"]
        == "src/myopia_twin/reporting/output_contract.py::_warning_block"
    )


def test_unsupported_fit_and_counterfactual_reports_share_classifier_low_confidence_flags() -> None:
    record = load_patient_record("examples/patient_longitudinal_minimal.json")
    classification = classify_patient_regimes(record)
    unsupported = type(classification.eyes[0])(
        eye="OD",
        regime="A",
        visit_count=1,
        supported_for_individual_fit=False,
        unsupported_reason="regime_a_refraction_only",
        inferable_parameters=("refractive_offset_composite",),
        confidence_flags=("cycloplegia_incomplete", "device_metadata_incomplete"),
        fit_support_preview=None,
    )

    fit_report = build_fit_report(
        patient_id=record.patient_id,
        eye="OD",
        observed_history=record.eye_history("OD"),
        classification=unsupported,
        fit_result=None,
    )
    counterfactual_report = build_counterfactual_report(
        patient_id=record.patient_id,
        eye="OD",
        observed_history=record.eye_history("OD"),
        classification=unsupported,
        fit_result=None,
    )

    assert fit_report["low_confidence_reasons"] == ["cycloplegia_incomplete", "device_metadata_incomplete"]
    assert counterfactual_report["warnings_and_disclaimers"]["low_confidence_reasons"] == [
        "cycloplegia_incomplete",
        "device_metadata_incomplete",
    ]
