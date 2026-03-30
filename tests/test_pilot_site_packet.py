from __future__ import annotations

import json
from pathlib import Path

from jsonschema import FormatChecker
from jsonschema.validators import Draft7Validator

from myopia_twin.io.pilot_site_packet import (
    assert_pilot_site_packet_valid,
    build_pilot_site_packet,
    load_pilot_site_packet_schema,
    validate_pilot_site_packet_payload,
)
from myopia_twin.io.pilot_transform import patient_longitudinal_from_pilot_visits
from myopia_twin.io.patient_schema import validate_patient_payload


ROOT = Path(__file__).resolve().parents[1]


def _load_json(path: Path) -> dict[str, object]:
    return json.loads(path.read_text(encoding="utf-8"))


def _example_dir() -> Path:
    return ROOT / "examples" / "pilot_site_packet"


def test_pilot_site_packet_schema_accepts_example_directory_packet() -> None:
    schema = load_pilot_site_packet_schema()
    Draft7Validator.check_schema(schema)
    validator = Draft7Validator(schema, format_checker=FormatChecker())
    payload = build_pilot_site_packet(_example_dir())

    errors = sorted(validator.iter_errors(payload), key=lambda item: list(item.absolute_path))
    assert errors == []


def test_pilot_site_packet_runtime_validation_accepts_example_directory_packet() -> None:
    payload = build_pilot_site_packet(_example_dir())

    report = validate_pilot_site_packet_payload(payload)

    assert report.valid
    assert report.error_count == 0
    assert_pilot_site_packet_valid(payload)


def test_pilot_site_packet_visit_templates_validate_and_bridge_to_patient_longitudinal() -> None:
    packet = build_pilot_site_packet(_example_dir())
    baseline = packet["templates"]["baseline_visit_template"]
    followup = packet["templates"]["followup_visit_template"]

    patient_payload = patient_longitudinal_from_pilot_visits(
        subject_profile={
            "study_subject_id": baseline["study_subject_id"],
            "patient_id": "demo-site-packet-001",
            "sex": "unknown",
            "parental_myopia_count": 1,
        },
        pilot_visits=[followup, baseline],
    )
    validation = validate_patient_payload(patient_payload)

    assert validation.valid
    assert patient_payload["visits"][0]["visit_date"] == baseline["visit_date"]
    assert patient_payload["visits"][1]["treatment"]["source_of_adherence"] == "parent_report"


def test_pilot_site_packet_templates_cover_critical_routes() -> None:
    packet = build_pilot_site_packet(_example_dir())
    templates = packet["templates"]

    baseline = templates["baseline_visit_template"]
    followup = templates["followup_visit_template"]
    cyclo = templates["cycloplegia_exception_template"]
    ortho_k = templates["ortho_k_washout_sequence_template"]
    adverse_event = templates["adverse_event_link_template"]

    assert baseline["refraction_context"]["refraction_class"] == "canonical"
    assert followup["treatment_context"]["source_of_adherence"] == "parent_report"
    assert followup["treatment_context"]["adherence_source_instrument"] == "structured_interview"
    assert "operator_recorded" in baseline["quality_flags"]
    assert cyclo["refraction_context"]["cycloplegia_exception"]["status"] == "documented_exception"
    assert any(step["washout_status"] == "incomplete" for step in ortho_k["steps"])
    assert any(step["washout_status"] == "complete" for step in ortho_k["steps"])
    assert adverse_event["adverse_event_context"]["status"] == "reported_in_sidecar"
    assert adverse_event["sidecar_minimum_record"]["event_id"] in adverse_event["adverse_event_context"]["event_ids"]


def test_pilot_site_packet_validation_rejects_inventory_gap() -> None:
    packet = build_pilot_site_packet(_example_dir())
    packet["templates"]["followup_visit_template"]["device_metadata"][0]["site_device_id"] = "AXL-NOT-IN-INVENTORY"

    report = validate_pilot_site_packet_payload(packet)

    assert not report.valid
    assert any("site inventory does not cover device ids" in issue.message for issue in report.errors)


def test_pilot_site_packet_validation_rejects_adverse_event_id_mismatch() -> None:
    packet = build_pilot_site_packet(_example_dir())
    packet["templates"]["adverse_event_link_template"]["sidecar_minimum_record"]["event_id"] = "AE-MISMATCH"

    report = validate_pilot_site_packet_payload(packet)

    assert not report.valid
    assert any("event_id must be present in adverse_event_context.event_ids" in issue.message for issue in report.errors)
