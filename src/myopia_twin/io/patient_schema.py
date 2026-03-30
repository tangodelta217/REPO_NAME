from __future__ import annotations

from dataclasses import dataclass
import json
from pathlib import Path
from typing import Any

import jsonschema
from jsonschema import FormatChecker
from jsonschema.validators import Draft7Validator, validator_for


def _default_schema_path() -> Path:
    return Path(__file__).resolve().parents[3] / "data" / "schemas" / "patient_longitudinal.schema.json"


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


@dataclass(frozen=True)
class SchemaValidationIssue:
    path: str
    message: str

    def to_json_dict(self) -> dict[str, object]:
        return {
            "message": self.message,
            "path": self.path,
        }


@dataclass(frozen=True)
class SchemaValidationReport:
    schema_path: str
    valid: bool
    error_count: int
    errors: tuple[SchemaValidationIssue, ...]

    def to_json_dict(self) -> dict[str, object]:
        return {
            "error_count": self.error_count,
            "errors": [item.to_json_dict() for item in self.errors],
            "schema_path": self.schema_path,
            "valid": self.valid,
        }


class PatientSchemaValidationError(ValueError):
    def __init__(self, report: SchemaValidationReport) -> None:
        self.report = report
        details = "; ".join(f"{item.path}: {item.message}" for item in report.errors)
        message = f"patient input failed schema validation against {report.schema_path}"
        if details:
            message = f"{message}: {details}"
        super().__init__(message)


def load_patient_schema(schema_path: str | Path | None = None) -> dict[str, Any]:
    path = Path(schema_path) if schema_path is not None else _default_schema_path()
    return json.loads(path.read_text(encoding="utf-8"))


def load_patient_payload(path: str | Path) -> dict[str, Any]:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def validate_patient_payload(
    payload: dict[str, Any],
    schema_path: str | Path | None = None,
) -> SchemaValidationReport:
    path = Path(schema_path) if schema_path is not None else _default_schema_path()
    schema = load_patient_schema(path)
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


def assert_patient_payload_valid(
    payload: dict[str, Any],
    schema_path: str | Path | None = None,
) -> SchemaValidationReport:
    report = validate_patient_payload(payload, schema_path=schema_path)
    if not report.valid:
        raise PatientSchemaValidationError(report)
    return report
