from __future__ import annotations

from myopia_twin.inference.constrained_fit import fit_constrained_eye
from myopia_twin.io.patient_loader import normalize_patient_payload
from myopia_twin.io.patient_loader import load_patient_record
from myopia_twin.io.regime_classifier import classify_patient_regimes
from myopia_twin.report.counterfactual_report import build_counterfactual_report
from myopia_twin.report.fit_report import build_fit_report


def _payload_with_legacy_environment_aliases() -> dict[str, object]:
    return {
        "patient_id": "demo-env-001",
        "date_of_birth": "2015-01-15",
        "sex": "female",
        "parental_myopia_count": 1,
        "visits": [
            {
                "visit_date": "2024-01-15",
                "outdoor_hours_per_day_band": "2-3",
                "nearwork_hours_per_day_band": "2-4",
                "eyes": [
                    {
                        "eye": "OD",
                        "spherical_equivalent_cycloplegic_D": -1.25,
                        "cycloplegia_flag": True,
                        "axial_length_mm": 23.45,
                    }
                ],
            }
        ],
    }


def test_loader_normalizes_legacy_environment_aliases_to_canonical_passthrough() -> None:
    record = normalize_patient_payload(_payload_with_legacy_environment_aliases())
    context = record.visits[0].environment_context

    assert context.outdoor_time_band == "2-3"
    assert context.near_work_band == "2-4"
    assert context.light_exposure_context is None
    assert context.school_intensity_proxy is None
    assert context.normalization_flags == (
        "environment_context_context_only_not_therapy",
        "environment_context_derived_from_deprecated_visit_level_aliases",
    )


def test_environment_context_is_preserved_in_fit_and_counterfactual_outputs() -> None:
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

    first_context = fit_report["observed_data_used"][0]["environment_context"]
    last_context = counterfactual_report["source_observed_environment_context"]

    assert first_context["outdoor_time_band"] == "2-3"
    assert first_context["near_work_band"] == "1-2"
    assert first_context["light_exposure_context"] == "mixed_school_day"
    assert first_context["normalization_flags"] == ["environment_context_context_only_not_therapy"]
    assert last_context["school_intensity_proxy"] == "exam_period_high_load"
    assert (
        counterfactual_report["traceability"]["source_observed_environment_context"]
        == "src/myopia_twin/io/patient_loader.py::normalize_patient_payload"
    )
