from __future__ import annotations

import json
from pathlib import Path

from jsonschema import FormatChecker
from jsonschema.validators import Draft7Validator

from myopia_twin.io.device_harmonization import (
    classify_device_harmonization,
    load_device_harmonization_policy,
    load_device_harmonization_policy_json,
)
from myopia_twin.io.qc_rules import evaluate_pilot_visit_qc
from myopia_twin.model.minimal import MinimalState
from myopia_twin.observation import (
    ObservationDeviceMetadata,
    ObservationOperator,
    ObservationProvenance,
    ObservationSessionMetadata,
)
from myopia_twin.population.frozen import nominal_population_params_v1


ROOT = Path(__file__).resolve().parents[1]


def _load_json(path: Path) -> dict[str, object]:
    return json.loads(path.read_text(encoding="utf-8"))


def _canonical_devices() -> tuple[ObservationDeviceMetadata, ...]:
    return (
        ObservationDeviceMetadata(
            device_role="axial_length",
            manufacturer="DemoCorp",
            model="AXL-1000",
            software_version="3.2.1",
            site_device_id="AXL-01",
            operator_code="OP-17",
            measurement_order=1,
            time_of_day_local="09:10",
            harmonization_status="canonical_same_stack",
        ),
        ObservationDeviceMetadata(
            device_role="refraction",
            manufacturer="DemoCorp",
            model="REF-200",
            software_version="5.0.0",
            site_device_id="REF-03",
            operator_code="OP-17",
            measurement_order=2,
            time_of_day_local="09:25",
            harmonization_status="canonical_same_stack",
        ),
        ObservationDeviceMetadata(
            device_role="keratometry",
            manufacturer="DemoCorp",
            model="KER-300",
            software_version="2.4.0",
            site_device_id="KER-02",
            operator_code="OP-17",
            measurement_order=3,
            time_of_day_local="09:35",
            harmonization_status="canonical_same_stack",
        ),
    )


def _state() -> MinimalState:
    return MinimalState(
        axial_length_mm=23.8,
        inhibition_mm_per_month=0.02,
        refractive_offset_D=28.1,
    )


def _pilot_visit_example() -> dict[str, object]:
    return _load_json(ROOT / "examples/pilot_visit_example.json")


def test_device_harmonization_policy_contract_covers_required_statuses() -> None:
    payload = load_device_harmonization_policy_json()
    manifest = load_device_harmonization_policy()

    expected_statuses = {
        "same_device_same_software",
        "same_device_software_changed",
        "mixed_device_harmonized",
        "mixed_device_unharmonized",
        "measurement_order_shift",
        "site_protocol_incomplete",
    }

    assert payload["contract_version"] == "device-harmonization-policy-v1"
    assert set(payload["statuses"]) == expected_statuses
    assert manifest.numeric_correction_allowed is False
    assert manifest.rule_for("mixed_device_unharmonized").support_for("axial_length") == "blocked"
    assert manifest.rule_for("mixed_device_harmonized").support_for("axial_length") == "low_confidence"


def test_site_device_qualification_example_validates_against_schema() -> None:
    schema = _load_json(ROOT / "data/schemas/site_device_qualification.schema.json")
    Draft7Validator.check_schema(schema)
    validator = Draft7Validator(schema, format_checker=FormatChecker())
    payload = _load_json(ROOT / "examples/site_device_qualification_example.json")

    errors = sorted(validator.iter_errors(payload), key=lambda item: list(item.absolute_path))
    assert errors == []


def test_classify_device_harmonization_distinguishes_required_statuses() -> None:
    devices = _canonical_devices()

    same_stack = classify_device_harmonization(
        devices=devices,
        mixed_device_with_previous_visits=False,
        software_changed_since_previous_visit=False,
    )
    assert same_stack.policy_status == "same_device_same_software"
    assert same_stack.numeric_correction_allowed is False

    software_changed = classify_device_harmonization(
        devices=devices,
        mixed_device_with_previous_visits=False,
        software_changed_since_previous_visit=True,
    )
    assert software_changed.policy_status == "same_device_software_changed"
    assert software_changed.support_for("spherical_equivalent") == "low_confidence"

    mixed_harmonized_devices = (
        ObservationDeviceMetadata(**{**devices[0].to_json_dict(), "harmonization_status": "harmonized_cross_stack"}),
        devices[1],
        devices[2],
    )
    mixed_harmonized = classify_device_harmonization(
        devices=mixed_harmonized_devices,
        mixed_device_with_previous_visits=True,
        software_changed_since_previous_visit=False,
    )
    assert mixed_harmonized.policy_status == "mixed_device_harmonized"
    assert mixed_harmonized.support_for("axial_length") == "low_confidence"

    mixed_unharmonized_devices = (
        ObservationDeviceMetadata(**{**devices[0].to_json_dict(), "harmonization_status": "mixed_unharmonized"}),
        devices[1],
        devices[2],
    )
    mixed_unharmonized = classify_device_harmonization(
        devices=mixed_unharmonized_devices,
        mixed_device_with_previous_visits=True,
        software_changed_since_previous_visit=False,
    )
    assert mixed_unharmonized.policy_status == "mixed_device_unharmonized"
    assert mixed_unharmonized.support_for("axial_length") == "blocked"
    assert mixed_unharmonized.support_for("keratometry") == "low_confidence"

    order_shift_devices = (
        devices[0],
        ObservationDeviceMetadata(**{**devices[1].to_json_dict(), "measurement_order": 3}),
        ObservationDeviceMetadata(**{**devices[2].to_json_dict(), "measurement_order": 2}),
    )
    order_shift = classify_device_harmonization(
        devices=order_shift_devices,
        mixed_device_with_previous_visits=False,
        software_changed_since_previous_visit=False,
    )
    assert order_shift.policy_status == "measurement_order_shift"

    incomplete = classify_device_harmonization(
        devices=devices,
        mixed_device_with_previous_visits=True,
        software_changed_since_previous_visit=False,
    )
    assert incomplete.policy_status == "site_protocol_incomplete"


def test_qc_policy_warns_for_measurement_order_shift_and_blocks_incomplete_protocol() -> None:
    order_shift_payload = _pilot_visit_example()
    order_shift_payload["device_metadata"][1]["measurement_order"] = 3
    order_shift_payload["device_metadata"][2]["measurement_order"] = 2
    order_shift_payload["quality_flags"] = [
        "canonical_refraction",
        "device_metadata_recorded",
        "software_version_recorded",
        "measurement_order_recorded",
        "time_of_day_recorded",
        "adherence_source_recorded",
        "operator_recorded",
        "device_harmonization_required"
    ]

    order_shift_result = evaluate_pilot_visit_qc(order_shift_payload)
    order_shift_codes = {item.code for item in order_shift_result.nonblocking_issues}

    assert order_shift_result.status == "warning"
    assert order_shift_result.canonical_for_model_conditioned_use is False
    assert "measurement_order_shift_review" in order_shift_codes

    incomplete_payload = _pilot_visit_example()
    incomplete_payload["device_session_context"]["mixed_device_with_previous_visits"] = True
    incomplete_payload["quality_flags"] = [
        "canonical_refraction",
        "device_metadata_recorded",
        "software_version_recorded",
        "measurement_order_recorded",
        "time_of_day_recorded",
        "adherence_source_recorded",
        "operator_recorded",
        "mixed_device_session",
        "device_harmonization_required"
    ]

    incomplete_result = evaluate_pilot_visit_qc(incomplete_payload)
    incomplete_codes = {item.code for item in incomplete_result.blocking_issues}

    assert incomplete_result.status == "block"
    assert "site_protocol_incomplete" in incomplete_codes


def test_observation_operator_uses_policy_for_device_review_and_protocol_block() -> None:
    software_changed_result = ObservationOperator(
        ObservationProvenance(
            device_metadata=_canonical_devices(),
            session_metadata=ObservationSessionMetadata(
                mixed_device_with_previous_visits=False,
                software_changed_since_previous_visit=True,
            ),
        )
    )(
        _state(),
        nominal_population_params_v1(),
        keratometry_D=43.0,
    )

    assert software_changed_result.overall_support_status == "low_confidence"
    assert software_changed_result.axial_length.support_status == "low_confidence"
    assert software_changed_result.spherical_equivalent.support_status == "low_confidence"
    assert software_changed_result.keratometry.support_status == "low_confidence"
    assert software_changed_result.spherical_equivalent.fit_value is not None
    assert "device_harmonization_status_same_device_software_changed" in software_changed_result.reason_codes

    incomplete_result = ObservationOperator(
        ObservationProvenance(
            device_metadata=_canonical_devices(),
            session_metadata=ObservationSessionMetadata(
                mixed_device_with_previous_visits=True,
                software_changed_since_previous_visit=False,
            ),
        )
    )(
        _state(),
        nominal_population_params_v1(),
        keratometry_D=43.0,
    )

    assert incomplete_result.overall_support_status == "blocked"
    assert incomplete_result.axial_length.support_status == "blocked"
    assert incomplete_result.spherical_equivalent.support_status == "blocked"
    assert incomplete_result.keratometry.support_status == "blocked"
    assert "site_protocol_incomplete" in incomplete_result.reason_codes
