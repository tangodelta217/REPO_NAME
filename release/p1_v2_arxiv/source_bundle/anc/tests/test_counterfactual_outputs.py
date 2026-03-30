from __future__ import annotations

from myopia_twin.analysis.robust_ranking import run_robust_counterfactual_ranking
from myopia_twin.inference.constrained_fit import fit_constrained_eye
from myopia_twin.io.patient_loader import load_patient_record
from myopia_twin.io.regime_classifier import classify_patient_regimes
from myopia_twin.report.counterfactual_report import build_counterfactual_report
from myopia_twin.reporting.output_contract import (
    build_counterfactual_output_contract,
    determine_counterfactual_output_status,
)
from myopia_twin.reporting.render_markdown import render_counterfactual_output_markdown
from myopia_twin.report.fit_report import build_set_valued_fit_result


def test_counterfactual_output_contract_separates_sections_and_axial_ranking_basis() -> None:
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
    set_fit = build_set_valued_fit_result(
        history,
        eye_classification,
        coarse_grid_points=5,
        refine_grid_points=5,
    )

    payload = build_counterfactual_output_contract(
        patient_id=record.patient_id,
        eye=eye_classification.eye,
        observed_history=history,
        classification=eye_classification,
        fit_result=fit_result,
        horizon_months=6,
        set_valued_fit_result=set_fit,
    )

    assert payload["status"] == "low_confidence"
    assert payload["ranking"]["basis"] == "axial_length_primary"
    assert set(payload) >= {
        "observed_data",
        "fitted_or_fixed_parameters",
        "counterfactual_scenarios",
        "ranking",
        "warnings_and_disclaimers",
    }
    orthok = next(
        item for item in payload["counterfactual_scenarios"] if item["scenario_name"] == "orthokeratology"
    )
    assert "predicted_structural_effect" in orthok
    assert "predicted_direct_optical_effect" in orthok
    assert "combined_output_projection" in orthok
    assert orthok["predicted_direct_optical_effect"]["delta_vs_no_treatment_spherical_equivalent_D"] != 0.0


def test_counterfactual_output_contract_blocks_data_quality_cases() -> None:
    record = load_patient_record("examples/patient_longitudinal_smoke_abstain.json")
    classification = classify_patient_regimes(record)
    eye_classification = classification.eyes[0]

    payload = build_counterfactual_output_contract(
        patient_id=record.patient_id,
        eye=eye_classification.eye,
        observed_history=record.eye_history(eye_classification.eye),
        classification=eye_classification,
        fit_result=None,
    )

    assert payload["status"] == "data_quality_blocked"
    assert payload["ranking"]["individualized_ranking_emitted"] is False
    assert payload["counterfactual_scenarios"] == []


def test_counterfactual_output_contract_never_ranks_regime_a_or_b_individually() -> None:
    record = load_patient_record("examples/patient_longitudinal_minimal.json")
    classification = classify_patient_regimes(record)
    unsupported = type(classification.eyes[0])(
        eye="OD",
        regime="A",
        visit_count=1,
        supported_for_individual_fit=False,
        unsupported_reason="regime_a_refraction_only",
        inferable_parameters=("refractive_offset_composite",),
        confidence_flags=("regime_a_refraction_only",),
        fit_support_preview=None,
    )

    payload = build_counterfactual_output_contract(
        patient_id=record.patient_id,
        eye="OD",
        observed_history=record.eye_history("OD"),
        classification=unsupported,
        fit_result=None,
    )

    assert payload["status"] == "unsupported_for_individual_fit"
    assert payload["ranking"]["individualized_ranking_emitted"] is False
    assert payload["ranking"]["ordered_scenarios"] == []


def test_output_status_helper_can_return_supported() -> None:
    classification = type("Classification", (), {
        "supported_for_individual_fit": True,
        "regime": "D",
        "unsupported_reason": None,
    })()
    fit_result = type("FitResult", (), {"support_status": "supported"})()
    set_fit = type("SetFit", (), {"support_status": "supported", "best_child": object()})()
    robust = type("Robust", (), {"decision": type("Decision", (), {"status": "evaluable"})()})()

    status = determine_counterfactual_output_status(
        classification=classification,
        fit_result=fit_result,
        set_valued_fit_result=set_fit,
        robust_ranking=robust,
    )

    assert status == "supported"


def test_beta_c_is_guarded_from_absolute_clinical_efficacy_reading() -> None:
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
    set_fit = build_set_valued_fit_result(
        history,
        eye_classification,
        coarse_grid_points=5,
        refine_grid_points=5,
    )
    payload = build_counterfactual_output_contract(
        patient_id=record.patient_id,
        eye=eye_classification.eye,
        observed_history=history,
        classification=eye_classification,
        fit_result=fit_result,
        horizon_months=6,
        set_valued_fit_result=set_fit,
    )
    markdown = render_counterfactual_output_markdown(payload)

    beta_c_entry = next(
        item for item in payload["fitted_or_fixed_parameters"]["frozen_population"] if item["name"] == "beta_C"
    )
    assert beta_c_entry["absolute_clinical_efficacy_claim"] is False
    assert beta_c_entry["interpretation_guardrail"] == "relative_signature_only_not_absolute_clinical_efficacy"
    assert "relative_signature_only_not_absolute_clinical_efficacy" in markdown


def test_legacy_counterfactual_report_builder_is_an_explicit_shim_to_canonical_contract() -> None:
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
    set_fit = build_set_valued_fit_result(
        history,
        eye_classification,
        coarse_grid_points=5,
        refine_grid_points=5,
    )

    canonical = build_counterfactual_output_contract(
        patient_id=record.patient_id,
        eye=eye_classification.eye,
        observed_history=history,
        classification=eye_classification,
        fit_result=fit_result,
        horizon_months=6,
        set_valued_fit_result=set_fit,
    )
    shim = build_counterfactual_report(
        patient_id=record.patient_id,
        eye=eye_classification.eye,
        observed_history=history,
        classification=eye_classification,
        fit_result=fit_result,
        horizon_months=6,
        set_valued_fit_result=set_fit,
    )

    assert shim == canonical
