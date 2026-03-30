from __future__ import annotations

import json
from pathlib import Path

from jsonschema.validators import validator_for


ROOT = Path(__file__).resolve().parents[1]

EXPECTED_SCHEMAS = {
    "data/schemas/patient_longitudinal.schema.json": {
        "dialect": "https://json-schema.org/draft/2020-12/schema",
        "role": "clinical_input_modern_contract",
        "validator": "Draft202012Validator",
    },
    "data/schemas/pilot_visit.schema.json": {
        "dialect": "http://json-schema.org/draft-07/schema#",
        "role": "pilot_visit_runtime_compat_contract",
        "validator": "Draft7Validator",
    },
    "data/schemas/pilot_site_packet.schema.json": {
        "dialect": "http://json-schema.org/draft-07/schema#",
        "role": "pilot_visit_runtime_compat_contract",
        "validator": "Draft7Validator",
    },
    "data/schemas/fit_result.schema.json": {
        "dialect": "http://json-schema.org/draft-07/schema#",
        "role": "reporting_runtime_compat_contract",
        "validator": "Draft7Validator",
    },
    "data/schemas/counterfactual_report.schema.json": {
        "dialect": "http://json-schema.org/draft-07/schema#",
        "role": "reporting_runtime_compat_contract",
        "validator": "Draft7Validator",
    },
}


def _load_json(path: Path) -> dict[str, object]:
    return json.loads(path.read_text(encoding="utf-8"))


def test_schema_dialect_policy_is_explicit_and_consistent() -> None:
    for relative_path, expected in EXPECTED_SCHEMAS.items():
        schema = _load_json(ROOT / relative_path)
        policy = schema["x_schema_dialect_policy"]

        assert schema["$schema"] == expected["dialect"]
        assert policy["policy_version"] == "schema-dialect-and-naming-normalization-v1"
        assert policy["mode"] == "bilingual_schema_policy"
        assert policy["policy_doc"] == "docs/adr/ADR-0011-schema-dialect-and-naming-normalization.md"
        assert (ROOT / policy["policy_doc"]).exists()
        assert policy["dialect_role"] == expected["role"]


def test_schema_validator_class_matches_declared_dialect() -> None:
    for relative_path, expected in EXPECTED_SCHEMAS.items():
        schema = _load_json(ROOT / relative_path)
        assert validator_for(schema).__name__ == expected["validator"]
