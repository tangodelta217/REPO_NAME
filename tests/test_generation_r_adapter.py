from __future__ import annotations

import json
from pathlib import Path

import pytest

from myopia_twin.external import (
    GenerationRSchemaValidationError,
    assert_generation_r_payload_valid,
    convert_generation_r_payload_to_patient_longitudinal_records,
    validate_generation_r_payload,
)


ROOT = Path(__file__).resolve().parents[1]
EXAMPLE_PATH = ROOT / "examples" / "external" / "generation_r_placeholder_extract.json"


def _load_example() -> dict[str, object]:
    return json.loads(EXAMPLE_PATH.read_text(encoding="utf-8"))


def test_generation_r_placeholder_extract_validates_against_schema() -> None:
    payload = _load_example()

    report = validate_generation_r_payload(payload)

    assert report.valid is True
    assert report.error_count == 0


def test_generation_r_schema_requires_sampling_frame_fields() -> None:
    payload = _load_example()
    del payload["children"][0]["visits"][0]["refraction_sampling_frame"]  # type: ignore[index]

    with pytest.raises(GenerationRSchemaValidationError):
        assert_generation_r_payload_valid(payload)


def test_generation_r_adapter_is_explicitly_validation_only_placeholder() -> None:
    payload = _load_example()

    with pytest.raises(NotImplementedError, match="placeholder-only"):
        convert_generation_r_payload_to_patient_longitudinal_records(payload)
