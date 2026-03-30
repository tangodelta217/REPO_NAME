from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import jsonschema
from jsonschema import FormatChecker
from jsonschema.validators import Draft7Validator, validator_for

from myopia_twin.io.patient_schema import SchemaValidationIssue, SchemaValidationReport


def _repo_root() -> Path:
    return Path(__file__).resolve().parents[3]


def generation_r_schema_path() -> Path:
    return _repo_root() / "data" / "external" / "schemas" / "generation_r_extract.schema.json"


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


class GenerationRSchemaValidationError(ValueError):
    def __init__(self, report: SchemaValidationReport) -> None:
        self.report = report
        details = "; ".join(f"{item.path}: {item.message}" for item in report.errors)
        message = f"Generation R input failed schema validation against {report.schema_path}"
        if details:
            message = f"{message}: {details}"
        super().__init__(message)


def load_generation_r_payload(path: str | Path) -> dict[str, Any]:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def validate_generation_r_payload(
    payload: dict[str, Any],
    schema_path: str | Path | None = None,
) -> SchemaValidationReport:
    path = Path(schema_path) if schema_path is not None else generation_r_schema_path()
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


def assert_generation_r_payload_valid(
    payload: dict[str, Any],
    schema_path: str | Path | None = None,
) -> SchemaValidationReport:
    report = validate_generation_r_payload(payload, schema_path=schema_path)
    if not report.valid:
        raise GenerationRSchemaValidationError(report)
    return report


def convert_generation_r_payload_to_patient_longitudinal_records(
    payload: dict[str, Any],
) -> tuple[dict[str, object], ...]:
    assert_generation_r_payload_valid(payload)
    raise NotImplementedError(
        "Generation R remains placeholder-only in this pass: collaboration-scoped extract validation is available, "
        "but a canonical patient_longitudinal mapping is not frozen because visit-date/export semantics and full field "
        "availability remain collaboration-dependent."
    )
