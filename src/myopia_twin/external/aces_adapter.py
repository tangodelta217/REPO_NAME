from __future__ import annotations

import json
from datetime import date
from pathlib import Path
from typing import Any

import jsonschema
from jsonschema import FormatChecker
from jsonschema.validators import Draft7Validator, validator_for

from myopia_twin.io.patient_schema import (
    PatientSchemaValidationError,
    SchemaValidationIssue,
    SchemaValidationReport,
    assert_patient_payload_valid,
)


def _repo_root() -> Path:
    return Path(__file__).resolve().parents[3]


def aces_schema_path() -> Path:
    return _repo_root() / "data" / "external" / "schemas" / "aces_longitudinal.schema.json"


def _path_to_string(path: tuple[object, ...]) -> str:
    if not path:
        return "$"
    parts = ["$"]
    for item in path:
        if isinstance(item, int):
            parts.append(f"[{item}]")
        else:
            parts.append(f".{item}")
    return "".join(parts)


def _path_sort_key(path: tuple[object, ...]) -> tuple[str, ...]:
    key: list[str] = []
    for item in path:
        if isinstance(item, int):
            key.append(f"[{item:08d}]")
        else:
            key.append(f".{item}")
    return tuple(key)


class AcesSchemaValidationError(ValueError):
    def __init__(self, report: SchemaValidationReport) -> None:
        self.report = report
        details = "; ".join(f"{item.path}: {item.message}" for item in report.errors)
        message = f"ACES input failed schema validation against {report.schema_path}"
        if details:
            message = f"{message}: {details}"
        super().__init__(message)


def load_aces_payload(path: str | Path) -> dict[str, Any]:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def validate_aces_payload(
    payload: dict[str, Any],
    schema_path: str | Path | None = None,
) -> SchemaValidationReport:
    path = Path(schema_path) if schema_path is not None else aces_schema_path()
    schema = json.loads(path.read_text(encoding="utf-8"))
    if schema.get("$schema") == "https://json-schema.org/draft/2020-12/schema":
        validator_cls = getattr(jsonschema, "Draft202012Validator", None) or Draft7Validator
    else:
        validator_cls = validator_for(schema)
    validator_cls.check_schema(schema)
    validator = validator_cls(schema, format_checker=FormatChecker())
    errors = sorted(
        validator.iter_errors(payload),
        key=lambda item: (_path_sort_key(tuple(item.absolute_path)), item.message),
    )
    issues = tuple(
        SchemaValidationIssue(
            path=_path_to_string(tuple(item.absolute_path)),
            message=item.message,
        )
        for item in errors
    )
    return SchemaValidationReport(
        schema_path=str(path),
        valid=not issues,
        error_count=len(issues),
        errors=issues,
    )


def assert_aces_payload_valid(
    payload: dict[str, Any],
    schema_path: str | Path | None = None,
) -> SchemaValidationReport:
    report = validate_aces_payload(payload, schema_path=schema_path)
    if not report.valid:
        raise AcesSchemaValidationError(report)
    return report


def _canonical_deviation_reason(cycloplegia_status: str) -> str | None:
    if cycloplegia_status == "complete":
        return None
    if cycloplegia_status == "partial":
        return "partial_cycloplegia"
    if cycloplegia_status == "none":
        return "no_cycloplegia"
    return "unknown"


def _refraction_context(cycloplegia_status: str) -> dict[str, object]:
    if cycloplegia_status == "complete":
        return {
            "refraction_class": "canonical",
            "cycloplegia_status": "complete",
            "canonical_deviation_reason": None,
        }
    return {
        "refraction_class": "noncanonical",
        "cycloplegia_status": cycloplegia_status,
        "canonical_deviation_reason": _canonical_deviation_reason(cycloplegia_status),
    }


def _visit_environment_context(visit: dict[str, Any]) -> dict[str, object] | None:
    environment = visit.get("environment_context")
    if environment is None:
        return None
    return {
        "outdoor_time_band": environment.get("outdoor_time_band"),
        "near_work_band": environment.get("near_work_band"),
        "light_exposure_context": environment.get("light_exposure_context"),
        "school_intensity_proxy": environment.get("school_intensity_proxy"),
    }


def _device_session_context(visit: dict[str, Any]) -> dict[str, object] | None:
    session = visit.get("device_session_context")
    if session is None:
        return None
    return {
        "mixed_device_with_previous_visits": bool(session.get("mixed_device_with_previous_visits", False)),
        "software_changed_since_previous_visit": bool(session.get("software_changed_since_previous_visit", False)),
    }


def _device_metadata(visit: dict[str, Any]) -> list[dict[str, object]] | None:
    metadata = visit.get("device_metadata")
    if metadata is None:
        return None
    return [
        {
            "device_role": item["device_role"],
            "manufacturer": item["manufacturer"],
            "model": item["model"],
            "software_version": item["software_version"],
            "site_device_id": item["site_device_id"],
            "operator_code": item["operator_code"],
            "measurement_order": item["measurement_order"],
            "time_of_day_local": item["time_of_day_local"],
            "harmonization_status": item["harmonization_status"],
            "same_hardware_as_previous_visit": item.get("same_hardware_as_previous_visit"),
            "same_software_as_previous_visit": item.get("same_software_as_previous_visit"),
            "calibration_date": item.get("calibration_date"),
            "serial_hash": item.get("serial_hash"),
        }
        for item in metadata
    ]


def _device_signature_by_role(visit: dict[str, Any]) -> dict[str, tuple[str, str, str, str]]:
    metadata = visit.get("device_metadata")
    if not metadata:
        return {}
    signature: dict[str, tuple[str, str, str, str]] = {}
    for item in metadata:
        role = str(item["device_role"])
        signature[role] = (
            str(item["manufacturer"]),
            str(item["model"]),
            str(item["site_device_id"]),
            str(item["software_version"]),
        )
    return signature


def _validate_eye_measurements(
    visit: dict[str, Any],
    *,
    patient_id: str,
    visit_date: str,
) -> None:
    seen_eyes: set[str] = set()
    cycloplegia_status = str(visit["cycloplegia_status"])
    for eye in visit["eyes"]:
        eye_label = str(eye["eye"])
        if eye_label in seen_eyes:
            raise ValueError(
                f"ACES adapter requires unique eyes per visit for {patient_id} at {visit_date}"
            )
        seen_eyes.add(eye_label)
        if cycloplegia_status == "complete" and eye.get("cycloplegia_flag") is False:
            raise ValueError(
                f"ACES adapter found explicit non-cycloplegic eye flag under complete cycloplegia "
                f"for {patient_id} at {visit_date} ({eye_label})"
            )


def _normalized_device_session_context(
    visit: dict[str, Any],
    *,
    previous_signature: dict[str, tuple[str, str, str, str]] | None,
    patient_id: str,
    visit_date: str,
) -> dict[str, object] | None:
    explicit = _device_session_context(visit)
    current_signature = _device_signature_by_role(visit)
    if previous_signature is None:
        if explicit is None:
            return None if not current_signature else {
                "mixed_device_with_previous_visits": False,
                "software_changed_since_previous_visit": False,
            }
        if explicit["mixed_device_with_previous_visits"] or explicit["software_changed_since_previous_visit"]:
            raise ValueError(
                f"ACES adapter found previous-visit device flags on first visit for {patient_id} at {visit_date}"
            )
        return explicit
    if not current_signature:
        return explicit

    current_roles = set(current_signature)
    previous_roles = set(previous_signature)
    shared_roles = current_roles & previous_roles
    inferred_mixed = current_roles != previous_roles or any(
        current_signature[role][:3] != previous_signature[role][:3] for role in shared_roles
    )
    inferred_software_changed = any(
        current_signature[role][3] != previous_signature[role][3] for role in shared_roles
    )
    if explicit is not None:
        if inferred_mixed and explicit["mixed_device_with_previous_visits"] is False:
            raise ValueError(
                f"ACES adapter found mixed-device contradiction for {patient_id} at {visit_date}"
            )
        if inferred_software_changed and explicit["software_changed_since_previous_visit"] is False:
            raise ValueError(
                f"ACES adapter found software-lineage contradiction for {patient_id} at {visit_date}"
            )
        return {
            "mixed_device_with_previous_visits": bool(
                explicit["mixed_device_with_previous_visits"] or inferred_mixed
            ),
            "software_changed_since_previous_visit": bool(
                explicit["software_changed_since_previous_visit"] or inferred_software_changed
            ),
        }
    return {
        "mixed_device_with_previous_visits": inferred_mixed,
        "software_changed_since_previous_visit": inferred_software_changed,
    }


def _map_eye_measurements(
    visit: dict[str, Any],
    *,
    cycloplegia_status: str,
) -> list[dict[str, object]]:
    mapped: list[dict[str, object]] = []
    for eye in visit["eyes"]:
        mapped.append(
            {
                "eye": eye["eye"],
                "axial_length_mm": eye.get("axial_length_mm"),
                "spherical_equivalent_cycloplegic_D": eye["spherical_equivalent_cycloplegic_D"],
                "cycloplegia_flag": (
                    True if cycloplegia_status == "complete" else eye.get("cycloplegia_flag")
                ),
                "keratometry_D": eye.get("keratometry_D"),
            }
        )
    return mapped


def convert_aces_payload_to_patient_longitudinal_records(
    payload: dict[str, Any],
) -> tuple[dict[str, object], ...]:
    assert_aces_payload_valid(payload)
    records: list[dict[str, object]] = []
    for patient in payload["patients"]:
        visits: list[dict[str, object]] = []
        previous_visit_date: date | None = None
        previous_signature: dict[str, tuple[str, str, str, str]] | None = None
        for visit in patient["visits"]:
            visit_date = date.fromisoformat(str(visit["visit_date"]))
            if previous_visit_date is not None and visit_date <= previous_visit_date:
                raise ValueError(
                    f"ACES adapter requires strictly increasing visit_date for {patient['source_patient_id']}"
                )
            _validate_eye_measurements(
                visit,
                patient_id=str(patient["source_patient_id"]),
                visit_date=str(visit["visit_date"]),
            )
            cycloplegia_status = str(visit["cycloplegia_status"])
            visits.append(
                {
                    "visit_date": visit["visit_date"],
                    "environment_context": _visit_environment_context(visit),
                    "treatment": {
                        "class": "unknown",
                    },
                    "refraction_context": _refraction_context(cycloplegia_status),
                    "device_session_context": _normalized_device_session_context(
                        visit,
                        previous_signature=previous_signature,
                        patient_id=str(patient["source_patient_id"]),
                        visit_date=str(visit["visit_date"]),
                    ),
                    "device_metadata": _device_metadata(visit),
                    "ortho_k_status": visit.get("ortho_k_status"),
                    "eyes": _map_eye_measurements(visit, cycloplegia_status=cycloplegia_status),
                }
            )
            previous_visit_date = visit_date
            previous_signature = _device_signature_by_role(visit) or previous_signature
        canonical = {
            "patient_id": patient["source_patient_id"],
            "date_of_birth": patient.get("date_of_birth"),
            "sex": patient["sex"],
            "ethnicity_bucket": patient.get("ethnicity_bucket"),
            "parental_myopia_count": patient["parental_myopia_count"],
            "visits": visits,
        }
        try:
            assert_patient_payload_valid(canonical)
        except PatientSchemaValidationError as exc:
            raise ValueError(
                f"ACES adapter produced invalid canonical payload for {patient['source_patient_id']}: {exc}"
            ) from exc
        records.append(canonical)
    return tuple(records)
