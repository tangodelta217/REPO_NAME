from __future__ import annotations

import json
from pathlib import Path

from jsonschema import FormatChecker
from jsonschema.validators import Draft7Validator


def _load_json(path: str) -> dict[str, object]:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def _validator(schema_path: str):
    schema = _load_json(schema_path)
    Draft7Validator.check_schema(schema)
    return Draft7Validator(schema, format_checker=FormatChecker())


def test_pilot_adverse_event_schema_accepts_example_payload() -> None:
    validator = _validator("data/schemas/pilot_adverse_event.schema.json")
    payload = _load_json("examples/pilot_adverse_event_example.json")
    errors = sorted(validator.iter_errors(payload), key=lambda item: list(item.absolute_path))
    assert errors == []


def test_pilot_adverse_event_schema_rejects_missing_narrative() -> None:
    validator = _validator("data/schemas/pilot_adverse_event.schema.json")
    payload = _load_json("examples/pilot_adverse_event_example.json")
    payload.pop("narrative_deidentified")

    errors = sorted(validator.iter_errors(payload), key=lambda item: list(item.absolute_path))

    assert errors
    assert any("narrative_deidentified" in error.message for error in errors)
