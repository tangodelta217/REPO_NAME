from __future__ import annotations

import json
from pathlib import Path

from jsonschema import FormatChecker
from jsonschema.validators import Draft7Validator


ROOT = Path(__file__).resolve().parents[1]


def _load_json(path: Path) -> dict[str, object]:
    return json.loads(path.read_text(encoding="utf-8"))


def test_observation_operator_schema_accepts_examples() -> None:
    schema = _load_json(ROOT / "data/schemas/observation_operator_result.schema.json")
    Draft7Validator.check_schema(schema)
    validator = Draft7Validator(schema, format_checker=FormatChecker())

    for example_path in sorted((ROOT / "examples/observation_cases").glob("*.json")):
        payload = _load_json(example_path)
        errors = sorted(validator.iter_errors(payload), key=lambda item: list(item.absolute_path))
        assert errors == [], example_path.name
