from myopia_twin.io.patient_schema import PatientSchemaValidationError, assert_patient_payload_valid, validate_patient_payload


def _valid_payload() -> dict[str, object]:
    return {
        "patient_id": "demo-001",
        "date_of_birth": "2016-01-15",
        "sex": "female",
        "parental_myopia_count": 1,
        "visits": [
            {
                "visit_date": "2024-01-15",
                "treatment": {
                    "class": "observation",
                },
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


def test_schema_validation_accepts_valid_payload() -> None:
    report = validate_patient_payload(_valid_payload())
    assert report.valid
    assert report.error_count == 0
    assert report.errors == ()


def test_schema_validation_rejects_missing_required_field() -> None:
    invalid = _valid_payload()
    invalid.pop("sex")

    report = validate_patient_payload(invalid)

    assert not report.valid
    assert report.error_count == 1
    assert report.errors[0].path == "$"
    assert "'sex' is a required property" in report.errors[0].message


def test_assert_patient_payload_valid_raises_for_invalid_payload() -> None:
    invalid = _valid_payload()
    invalid["visits"] = []

    try:
        assert_patient_payload_valid(invalid)
    except PatientSchemaValidationError as exc:
        assert exc.report.error_count == 1
        assert exc.report.errors[0].message in {"[] should be non-empty", "[] is too short"}
    else:
        raise AssertionError("expected schema validation error")


def test_schema_validation_rejects_missing_explicit_cycloplegia_flag() -> None:
    invalid = _valid_payload()
    invalid["visits"][0]["eyes"][0].pop("cycloplegia_flag")

    report = validate_patient_payload(invalid)

    assert not report.valid
    assert report.error_count == 1
    assert report.errors[0].path == "$.visits[0].eyes[0]"
    assert "'cycloplegia_flag' is a required property" in report.errors[0].message


def test_schema_validation_rejects_canonical_refraction_without_complete_cycloplegia() -> None:
    invalid = _valid_payload()
    invalid["visits"][0]["refraction_context"] = {
        "refraction_class": "canonical",
        "cycloplegia_status": "partial",
        "canonical_deviation_reason": None,
    }

    report = validate_patient_payload(invalid)

    assert not report.valid
    assert any("complete" in item.message for item in report.errors)


def test_schema_validation_rejects_canonical_ortho_k_visit_without_complete_washout() -> None:
    invalid = _valid_payload()
    invalid["visits"][0]["refraction_context"] = {
        "refraction_class": "canonical",
        "cycloplegia_status": "complete",
        "canonical_deviation_reason": None,
    }
    invalid["visits"][0]["ortho_k_status"] = {
        "current_or_recent_use": True,
        "washout_status": "incomplete",
        "washout_hours": 24,
        "optical_contamination_status": "present",
    }

    report = validate_patient_payload(invalid)

    assert not report.valid
    assert any("complete" in item.message or "none" in item.message for item in report.errors)
