from __future__ import annotations

import json
from pathlib import Path

import pytest

from myopia_twin.external import (
    AcesSchemaValidationError,
    convert_aces_payload_to_patient_longitudinal_records,
    validate_aces_payload,
)
from myopia_twin.io.patient_schema import validate_patient_payload


ROOT = Path(__file__).resolve().parents[1]
EXAMPLE_PATH = ROOT / "examples" / "external" / "aces_placeholder_extract.json"


def _load_example() -> dict[str, object]:
    return json.loads(EXAMPLE_PATH.read_text(encoding="utf-8"))


def test_aces_placeholder_extract_validates_against_schema() -> None:
    payload = _load_example()

    report = validate_aces_payload(payload)

    assert report.valid is True
    assert report.error_count == 0


def test_aces_adapter_converts_placeholder_extract_to_canonical_patient_payload() -> None:
    payload = _load_example()

    records = convert_aces_payload_to_patient_longitudinal_records(payload)

    assert len(records) == 1
    record = records[0]
    validation = validate_patient_payload(record)
    assert validation.valid is True
    assert record["patient_id"] == "ACES-DEMO-0001"
    assert record["visits"][0]["treatment"]["class"] == "unknown"
    assert record["visits"][0]["refraction_context"]["refraction_class"] == "canonical"
    assert record["visits"][0]["eyes"][0]["eye"] == "OD"
    assert record["visits"][1]["eyes"][1]["axial_length_mm"] == 23.13


def test_aces_adapter_marks_noncomplete_cycloplegia_as_noncanonical() -> None:
    payload = _load_example()
    payload["patients"][0]["visits"][1]["cycloplegia_status"] = "partial"  # type: ignore[index]
    payload["patients"][0]["visits"][1]["eyes"][0]["cycloplegia_flag"] = False  # type: ignore[index]
    payload["patients"][0]["visits"][1]["eyes"][1]["cycloplegia_flag"] = False  # type: ignore[index]

    record = convert_aces_payload_to_patient_longitudinal_records(payload)[0]

    assert record["visits"][1]["refraction_context"]["refraction_class"] == "noncanonical"
    assert record["visits"][1]["refraction_context"]["canonical_deviation_reason"] == "partial_cycloplegia"


def test_aces_schema_requires_visit_date() -> None:
    payload = _load_example()
    del payload["patients"][0]["visits"][0]["visit_date"]  # type: ignore[index]

    with pytest.raises(AcesSchemaValidationError):
        convert_aces_payload_to_patient_longitudinal_records(payload)


def test_aces_adapter_rejects_nonmonotonic_visit_dates() -> None:
    payload = _load_example()
    payload["patients"][0]["visits"][1]["visit_date"] = "2011-09-19"  # type: ignore[index]

    with pytest.raises(ValueError, match="strictly increasing visit_date"):
        convert_aces_payload_to_patient_longitudinal_records(payload)


def test_aces_adapter_rejects_duplicate_eye_per_visit() -> None:
    payload = _load_example()
    payload["patients"][0]["visits"][0]["eyes"][1]["eye"] = "OD"  # type: ignore[index]

    with pytest.raises(ValueError, match="unique eyes per visit"):
        convert_aces_payload_to_patient_longitudinal_records(payload)


def test_aces_adapter_rejects_complete_cycloplegia_with_false_eye_flag() -> None:
    payload = _load_example()
    payload["patients"][0]["visits"][0]["eyes"][0]["cycloplegia_flag"] = False  # type: ignore[index]

    with pytest.raises(ValueError, match="complete cycloplegia"):
        convert_aces_payload_to_patient_longitudinal_records(payload)


def test_aces_adapter_inferrs_same_stack_session_context_from_device_metadata() -> None:
    payload = _load_example()
    del payload["patients"][0]["visits"][1]["device_session_context"]  # type: ignore[index]

    record = convert_aces_payload_to_patient_longitudinal_records(payload)[0]

    assert record["visits"][1]["device_session_context"] == {
        "mixed_device_with_previous_visits": False,
        "software_changed_since_previous_visit": False,
    }


def test_aces_adapter_rejects_device_session_contradiction() -> None:
    payload = _load_example()
    payload["patients"][0]["visits"][1]["device_metadata"][0]["site_device_id"] = "ACES-AXL-02"  # type: ignore[index]
    payload["patients"][0]["visits"][1]["device_session_context"]["mixed_device_with_previous_visits"] = False  # type: ignore[index]

    with pytest.raises(ValueError, match="mixed-device contradiction"):
        convert_aces_payload_to_patient_longitudinal_records(payload)
