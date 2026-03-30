from __future__ import annotations

from myopia_twin.io.patient_loader import normalize_patient_payload
from myopia_twin.onset import build_onset_feature_vector, build_onset_report


def _visit_metadata(
    *,
    mixed_device: bool = False,
    software_changed: bool = False,
    refraction_class: str = "canonical",
    cycloplegia_status: str = "complete",
    canonical_deviation_reason=None,
    current_or_recent_ortho_k: bool = False,
    washout_status: str = "not_applicable",
    optical_contamination_status: str = "none",
    harmonization_status: str = "canonical_same_stack",
) -> dict[str, object]:
    return {
        "environment_context": {
            "outdoor_time_band": "1-2",
            "near_work_band": "2-4",
            "light_exposure_context": "school_day",
            "school_intensity_proxy": "standard_school_term",
        },
        "treatment": {
            "class": "observation",
        },
        "refraction_context": {
            "refraction_class": refraction_class,
            "cycloplegia_status": cycloplegia_status,
            "canonical_deviation_reason": canonical_deviation_reason,
        },
        "device_session_context": {
            "mixed_device_with_previous_visits": mixed_device,
            "software_changed_since_previous_visit": software_changed,
        },
        "device_metadata": [
            {
                "device_role": "axial_length",
                "manufacturer": "DemoCorp",
                "model": "AXL-1000",
                "software_version": "3.2.1",
                "site_device_id": "AXL-MAD-01",
                "operator_code": "OP-17",
                "measurement_order": 1,
                "time_of_day_local": "09:10",
                "harmonization_status": harmonization_status,
            },
            {
                "device_role": "refraction",
                "manufacturer": "DemoCorp",
                "model": "REF-200",
                "software_version": "5.0.0",
                "site_device_id": "REF-MAD-03",
                "operator_code": "OP-17",
                "measurement_order": 2,
                "time_of_day_local": "09:25",
                "harmonization_status": harmonization_status,
            },
        ],
        "ortho_k_status": {
            "current_or_recent_use": current_or_recent_ortho_k,
            "washout_status": washout_status,
            "washout_hours": None,
            "optical_contamination_status": optical_contamination_status,
        },
    }


def _payload(visits: list[dict[str, object]]) -> dict[str, object]:
    return {
        "patient_id": "onset-demo-001",
        "date_of_birth": "2015-01-15",
        "sex": "female",
        "parental_myopia_count": 1,
        "visits": visits,
    }


def test_onset_feature_vector_uses_latest_visit_and_prior_al_interval() -> None:
    record = normalize_patient_payload(
        _payload(
            [
                {
                    "visit_date": "2024-01-15",
                    **_visit_metadata(),
                    "eyes": [
                        {
                            "eye": "OD",
                            "axial_length_mm": 23.18,
                            "spherical_equivalent_cycloplegic_D": 0.45,
                            "cycloplegia_flag": True,
                        }
                    ],
                },
                {
                    "visit_date": "2024-07-15",
                    **_visit_metadata(),
                    "eyes": [
                        {
                            "eye": "OD",
                            "axial_length_mm": 23.36,
                            "spherical_equivalent_cycloplegic_D": 0.10,
                            "cycloplegia_flag": True,
                        }
                    ],
                },
            ]
        )
    )

    features = build_onset_feature_vector(record, "OD")

    assert features.evaluated_visit_index == 1
    assert features.prior_visit_index == 0
    assert features.prior_axial_change_available
    assert features.axial_length_excess_mm is not None
    assert features.axial_length_excess_mm > 0.0
    assert features.refractive_deviation_from_reference_D is not None
    assert features.refractive_deviation_from_reference_D < 0.0
    assert features.prior_axial_length_change_excess_mm is not None
    assert features.prior_axial_length_change_excess_mm > 0.0
    assert features.same_device_preferred


def test_onset_report_marks_high_risk_when_two_or_more_signals_support_risk() -> None:
    record = normalize_patient_payload(
        _payload(
            [
                {
                    "visit_date": "2024-01-15",
                    **_visit_metadata(),
                    "eyes": [
                        {
                            "eye": "OD",
                            "axial_length_mm": 23.18,
                            "spherical_equivalent_cycloplegic_D": 0.45,
                            "cycloplegia_flag": True,
                        }
                    ],
                },
                {
                    "visit_date": "2024-07-15",
                    **_visit_metadata(),
                    "eyes": [
                        {
                            "eye": "OD",
                            "axial_length_mm": 23.36,
                            "spherical_equivalent_cycloplegic_D": 0.10,
                            "cycloplegia_flag": True,
                        }
                    ],
                },
            ]
        )
    )

    report = build_onset_report(record, "OD").to_json_dict()

    assert report["status"] == "supported"
    assert report["risk_tier"] == "high"
    assert report["module_role"] == "companion_module_not_core_progression_state"
    evidence_codes = {item["code"] for item in report["supporting_evidence"]}
    assert "cycloplegic_refraction_below_reference" in evidence_codes
    assert "axial_length_above_reference" in evidence_codes
    assert "prior_axial_change_above_reference" in evidence_codes


def test_onset_report_downgrades_when_prior_axial_change_is_unavailable() -> None:
    record = normalize_patient_payload(
        _payload(
            [
                {
                    "visit_date": "2024-07-15",
                    **_visit_metadata(),
                    "eyes": [
                        {
                            "eye": "OD",
                            "axial_length_mm": 23.36,
                            "spherical_equivalent_cycloplegic_D": 0.10,
                            "cycloplegia_flag": True,
                        }
                    ],
                }
            ]
        )
    )

    report = build_onset_report(record, "OD").to_json_dict()

    assert report["status"] == "low_confidence"
    assert "prior_axial_length_change_unavailable" in report["missingness_warnings"]
    assert "prior_axial_length_change_unavailable" in report["low_confidence_reasons"]


def test_onset_report_blocks_ortho_k_contaminated_refraction() -> None:
    record = normalize_patient_payload(
        _payload(
            [
                {
                    "visit_date": "2024-01-15",
                    **_visit_metadata(
                        refraction_class="noncanonical",
                        cycloplegia_status="complete",
                        canonical_deviation_reason="post_ortho_k_without_washout",
                        current_or_recent_ortho_k=True,
                        washout_status="incomplete",
                        optical_contamination_status="present",
                    ),
                    "eyes": [
                        {
                            "eye": "OD",
                            "axial_length_mm": 23.30,
                            "spherical_equivalent_cycloplegic_D": 0.30,
                            "cycloplegia_flag": True,
                        }
                    ],
                }
            ]
        )
    )

    report = build_onset_report(record, "OD").to_json_dict()

    assert report["status"] == "blocked"
    assert report["risk_tier"] == "indeterminate"
    assert "ortho_k_optical_contamination" in report["low_confidence_reasons"]


def test_onset_report_marks_already_myopic_as_not_applicable() -> None:
    record = normalize_patient_payload(
        _payload(
            [
                {
                    "visit_date": "2024-07-15",
                    **_visit_metadata(mixed_device=True),
                    "eyes": [
                        {
                            "eye": "OD",
                            "axial_length_mm": 23.30,
                            "spherical_equivalent_cycloplegic_D": -0.25,
                            "cycloplegia_flag": True,
                        }
                    ],
                }
            ]
        )
    )

    report = build_onset_report(record, "OD").to_json_dict()

    assert report["status"] == "not_applicable"
    assert report["risk_tier"] == "already_myopic"
    evidence_codes = {item["code"] for item in report["supporting_evidence"]}
    assert "already_myopic_on_cycloplegic_refraction" in evidence_codes
    assert "mixed_device_session" in report["provenance_warnings"]
