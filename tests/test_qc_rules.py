from __future__ import annotations

import json
from pathlib import Path

from myopia_twin.io.qc_rules import evaluate_pilot_visit_qc


def _load_example() -> dict[str, object]:
    return json.loads(Path("examples/pilot_visit_example.json").read_text(encoding="utf-8"))


def test_qc_rules_accept_canonical_complete_visit_example() -> None:
    result = evaluate_pilot_visit_qc(_load_example())

    assert result.status == "pass"
    assert result.canonical_for_model_conditioned_use
    assert result.missing_required_quality_flags == ()
    assert result.blocking_issues == ()
    assert result.nonblocking_issues == ()


def test_qc_rules_block_noncanonical_ortho_k_contaminated_visit() -> None:
    payload = _load_example()
    payload["refraction_context"]["refraction_class"] = "noncanonical"
    payload["refraction_context"]["cycloplegia_status"] = "partial"
    payload["refraction_context"]["canonical_deviation_reason"] = "post_ortho_k_without_washout"
    payload["refraction_context"]["cycloplegia_exception"] = {
        "status": "documented_exception",
        "reason_code": "protocol_deviation",
        "note_deidentified": "Cycloplegia exception recorded."
    }
    payload["treatment_context"]["current_treatment_class"] = "orthokeratology"
    payload["treatment_context"]["adherence_band"] = "high"
    payload["treatment_context"]["source_of_adherence"] = "parent_report"
    payload["treatment_context"]["adherence_source_instrument"] = "structured_interview"
    payload["treatment_context"]["ortho_k_status"]["current_or_recent_use"] = True
    payload["treatment_context"]["ortho_k_status"]["washout_status"] = "incomplete"
    payload["treatment_context"]["ortho_k_status"]["washout_hours"] = 24
    payload["treatment_context"]["ortho_k_status"]["optical_contamination_status"] = "present"
    payload["quality_flags"] = [
        "noncanonical_refraction",
        "device_metadata_recorded",
        "software_version_recorded",
        "measurement_order_recorded",
        "time_of_day_recorded",
        "adherence_source_recorded",
        "operator_recorded",
        "washout_incomplete",
        "ortho_k_optical_contamination",
        "cycloplegia_incomplete",
        "native_eye_not_recovered"
    ]

    result = evaluate_pilot_visit_qc(payload)
    blocking_codes = {item.code for item in result.blocking_issues}

    assert result.status == "block"
    assert not result.canonical_for_model_conditioned_use
    assert "noncanonical_refraction_for_model_conditioned_use" in blocking_codes
    assert "ortho_k_washout_incomplete" in blocking_codes
    assert "ortho_k_native_eye_not_recovered" in blocking_codes
    assert "ortho_k_optical_contamination_present" in blocking_codes
    assert "cycloplegia_exception_not_documented" not in blocking_codes


def test_qc_rules_warn_for_harmonized_mixed_device_and_software_change() -> None:
    payload = _load_example()
    payload["device_session_context"]["mixed_device_with_previous_visits"] = True
    payload["device_session_context"]["software_changed_since_previous_visit"] = True
    payload["device_metadata"][0]["harmonization_status"] = "harmonized_cross_stack"
    payload["device_metadata"][1]["harmonization_status"] = "harmonized_cross_stack"
    payload["quality_flags"] = [
        "canonical_refraction",
        "device_metadata_recorded",
        "software_version_recorded",
        "measurement_order_recorded",
        "time_of_day_recorded",
        "adherence_source_recorded",
        "operator_recorded",
        "mixed_device_session",
        "software_changed_since_previous_visit",
        "device_harmonization_required"
    ]

    result = evaluate_pilot_visit_qc(payload)
    nonblocking_codes = {item.code for item in result.nonblocking_issues}

    assert result.status == "warning"
    assert not result.canonical_for_model_conditioned_use
    assert result.blocking_issues == ()
    assert "mixed_device_session_review" in nonblocking_codes
    assert "software_changed_review" in nonblocking_codes


def test_qc_rules_block_when_required_quality_flag_is_not_serialized() -> None:
    payload = _load_example()
    payload["device_session_context"]["software_changed_since_previous_visit"] = True

    result = evaluate_pilot_visit_qc(payload)
    blocking_codes = {item.code for item in result.blocking_issues}

    assert result.status == "block"
    assert "required_quality_flags_not_coded" in blocking_codes
    assert "software_changed_since_previous_visit" in result.missing_required_quality_flags


def test_qc_rules_block_when_measured_keratometry_lacks_device_role_provenance() -> None:
    payload = _load_example()
    payload["device_metadata"] = [
        item
        for item in payload["device_metadata"]
        if item["device_role"] != "keratometry"
    ]

    result = evaluate_pilot_visit_qc(payload)
    blocking_codes = {item.code for item in result.blocking_issues}

    assert result.status == "block"
    assert "device_role_coverage_incomplete" in blocking_codes
    assert "keratometry_device_role_missing" in result.missing_required_quality_flags
