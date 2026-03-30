from math import isclose

from myopia_twin.io.patient_loader import load_patient_record, normalize_patient_payload


def _canonical_visit_metadata(order_offset: int = 0) -> dict[str, object]:
    return {
        "refraction_context": {
            "refraction_class": "canonical",
            "cycloplegia_status": "complete",
            "canonical_deviation_reason": None,
        },
        "device_session_context": {
            "mixed_device_with_previous_visits": False,
            "software_changed_since_previous_visit": False,
        },
        "device_metadata": [
            {
                "device_role": "axial_length",
                "manufacturer": "DemoCorp",
                "model": "AXL-1000",
                "software_version": "3.2.1",
                "site_device_id": "AXL-MAD-01",
                "operator_code": "OP-17",
                "measurement_order": 1 + order_offset,
                "time_of_day_local": "09:10",
                "harmonization_status": "canonical_same_stack",
            },
            {
                "device_role": "refraction",
                "manufacturer": "DemoCorp",
                "model": "REF-200",
                "software_version": "5.0.0",
                "site_device_id": "REF-MAD-03",
                "operator_code": "OP-17",
                "measurement_order": 2 + order_offset,
                "time_of_day_local": "09:25",
                "harmonization_status": "canonical_same_stack",
            },
            {
                "device_role": "keratometry",
                "manufacturer": "DemoCorp",
                "model": "KER-300",
                "software_version": "2.4.0",
                "site_device_id": "KER-MAD-02",
                "operator_code": "OP-17",
                "measurement_order": 3 + order_offset,
                "time_of_day_local": "09:35",
                "harmonization_status": "canonical_same_stack",
            },
        ],
        "ortho_k_status": {
            "current_or_recent_use": False,
            "washout_status": "not_applicable",
            "washout_hours": None,
            "optical_contamination_status": "none",
        },
    }


def _payload() -> dict[str, object]:
    return {
        "patient_id": "demo-bridge-001",
        "date_of_birth": "2015-01-15",
        "sex": "male",
        "parental_myopia_count": 2,
        "visits": [
            {
                "visit_date": "2024-07-15",
                **_canonical_visit_metadata(),
                "treatment": {
                    "class": "atropine",
                    "adherence_band": "medium",
                    "source_of_adherence": "parent_report",
                    "adherence_source_instrument": "structured_interview",
                    "atropine_concentration_percent": 0.01,
                },
                "adverse_event_context": {
                    "status": "none_reported",
                    "event_ids": [],
                },
                "eyes": [
                    {
                        "eye": "OS",
                        "spherical_equivalent_cycloplegic_D": -1.90,
                        "axial_length_mm": 23.73,
                        "cycloplegia_flag": True,
                        "keratometry_D": 43.1,
                    },
                    {
                        "eye": "OD",
                        "spherical_equivalent_cycloplegic_D": -1.75,
                        "axial_length_mm": 23.65,
                        "cycloplegia_flag": True,
                        "keratometry_D": 42.9,
                    },
                ],
            },
            {
                "visit_date": "2024-01-15",
                **_canonical_visit_metadata(),
                "adverse_event_context": {
                    "status": "not_captured",
                    "event_ids": [],
                },
                "eyes": [
                    {
                        "eye": "OD",
                        "spherical_equivalent_cycloplegic_D": -1.25,
                        "axial_length_mm": 23.45,
                        "cycloplegia_flag": True,
                        "keratometry_D": 43.0,
                    },
                    {
                        "eye": "OS",
                        "spherical_equivalent_cycloplegic_D": -1.35,
                        "axial_length_mm": 23.52,
                        "cycloplegia_flag": True,
                        "keratometry_D": 43.2,
                    },
                ],
            },
        ],
    }


def test_normalize_patient_payload_sorts_visits_and_computes_ages() -> None:
    record = normalize_patient_payload(_payload())

    assert record.patient_id == "demo-bridge-001"
    assert record.available_eyes == ("OD", "OS")
    assert "visits_reordered_by_date" in record.normalization_flags
    assert record.visits[0].visit_date.isoformat() == "2024-01-15"
    assert record.visits[1].visit_date.isoformat() == "2024-07-15"
    assert record.visits[0].eyes[0].eye == "OD"
    assert isclose(record.visits[0].age_years or 0.0, 9.0, rel_tol=0.0, abs_tol=0.01)
    assert isclose(record.visits[1].months_from_baseline, 6.0, rel_tol=0.0, abs_tol=0.05)
    assert record.visits[0].observational_metadata.refraction_context.cycloplegia_status == "complete"
    assert "device_metadata_recorded" in record.visits[0].observational_metadata.derived_quality_flags


def test_loader_maps_adherence_band_and_legacy_profile() -> None:
    record = normalize_patient_payload(_payload())
    follow_up = record.visits[1]

    assert follow_up.treatment.treatment_class == "atropine"
    assert isclose(follow_up.treatment.adherence_effective or 0.0, 0.66, abs_tol=1e-12)
    assert "band_mapped_adherence_effective" in follow_up.treatment.confidence_flags
    assert follow_up.treatment.source_of_adherence == "parent_report"
    assert follow_up.treatment.adherence_source_instrument == "structured_interview"
    assert follow_up.adverse_event_context.status == "none_reported"
    baseline_profile = record.baseline_profile()
    assert baseline_profile is not None
    assert baseline_profile.parental_myopia_count == 2
    assert baseline_profile.sex == "male"


def test_loader_bridges_treatment_and_cycloplegia_metadata_to_observation_provenance() -> None:
    record = normalize_patient_payload(_payload())
    follow_up = record.eye_history("OD")[1]

    constrained = follow_up.to_constrained_fit_visit(include_observation_provenance=True)
    provenance = constrained.observation_provenance

    assert provenance is not None
    assert provenance.cycloplegia_exception_status == "not_applicable"
    assert provenance.adherence_state == "partial"
    assert provenance.source_of_adherence == "parent_report"
    assert provenance.adherence_source_instrument == "structured_interview"


def test_load_patient_record_reads_from_disk(tmp_path) -> None:
    path = tmp_path / "patient.json"
    path.write_text(
        """{
  "patient_id": "demo-bridge-001",
  "date_of_birth": "2015-01-15",
  "sex": "male",
  "parental_myopia_count": 0,
  "visits": [
    {
      "visit_date": "2024-01-15",
      "eyes": [
        {
          "eye": "OD",
          "spherical_equivalent_cycloplegic_D": -1.0,
          "cycloplegia_flag": true
        }
      ]
    }
  ]
}
""",
        encoding="utf-8",
    )

    record = load_patient_record(path)

    assert record.source_path == str(path)
    assert record.eye_history("OD")[0].spherical_equivalent_cycloplegic_D == -1.0
