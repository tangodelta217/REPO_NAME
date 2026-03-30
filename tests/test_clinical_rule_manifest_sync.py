from __future__ import annotations

import json
from pathlib import Path

from myopia_twin.io._generated_clinical_rules import (
    CLINICAL_RULE_MANIFEST_ID,
    CLINICAL_RULE_MANIFEST_PATH,
    CLINICAL_RULE_MANIFEST_VERSION,
    DERIVED_QUALITY_FLAGS,
    QUALITY_FLAGS_BLOCKING,
    QUALITY_FLAGS_NONBLOCKING,
)
from myopia_twin.io.clinical_rule_codegen import load_clinical_rule_manifest, render_schema_fragment


ROOT = Path(__file__).resolve().parents[1]


def _load_json(path: Path) -> dict[str, object]:
    return json.loads(path.read_text(encoding="utf-8"))


def test_generated_clinical_rule_assets_match_manifest_source() -> None:
    manifest = load_clinical_rule_manifest()
    generated_fragment = _load_json(ROOT / "data/schemas/generated/clinical_rule_fragments_v1.json")

    assert manifest["manifest_id"] == CLINICAL_RULE_MANIFEST_ID
    assert manifest["manifest_version"] == CLINICAL_RULE_MANIFEST_VERSION
    assert CLINICAL_RULE_MANIFEST_PATH == "docs/clinical/CLINICAL_RULE_MANIFEST_v1.json"
    assert generated_fragment == render_schema_fragment(manifest)


def test_patient_longitudinal_schema_enums_are_synced_with_generated_fragment() -> None:
    schema = _load_json(ROOT / "data/schemas/patient_longitudinal.schema.json")
    fragment = _load_json(ROOT / "data/schemas/generated/clinical_rule_fragments_v1.json")["patient_longitudinal"]
    visit_properties = schema["properties"]["visits"]["items"]["properties"]

    assert schema["x_clinical_rule_manifest"]["manifest_id"] == CLINICAL_RULE_MANIFEST_ID
    assert visit_properties["refraction_context"]["properties"]["canonical_deviation_reason"]["enum"] == fragment[
        "canonical_deviation_reason_enum"
    ]
    assert visit_properties["device_metadata"]["items"]["properties"]["device_role"]["enum"] == fragment["device_role_enum"]
    assert visit_properties["device_metadata"]["items"]["properties"]["harmonization_status"]["enum"] == fragment[
        "harmonization_status_enum"
    ]
    assert visit_properties["ortho_k_status"]["properties"]["washout_status"]["enum"] == fragment["washout_status_enum"]
    assert visit_properties["ortho_k_status"]["properties"]["optical_contamination_status"]["enum"] == fragment[
        "optical_contamination_status_enum"
    ]


def test_pilot_visit_schema_and_qc_flags_are_synced_with_generated_fragment() -> None:
    schema = _load_json(ROOT / "data/schemas/pilot_visit.schema.json")
    fragment = _load_json(ROOT / "data/schemas/generated/clinical_rule_fragments_v1.json")["pilot_visit"]

    assert schema["x_clinical_rule_manifest"]["manifest_id"] == CLINICAL_RULE_MANIFEST_ID
    assert schema["properties"]["refraction_context"]["properties"]["canonical_deviation_reason"]["enum"] == fragment[
        "canonical_deviation_reason_enum"
    ]
    assert schema["properties"]["device_metadata"]["items"]["properties"]["device_role"]["enum"] == fragment["device_role_enum"]
    assert schema["properties"]["device_metadata"]["items"]["properties"]["harmonization_status"]["enum"] == fragment[
        "harmonization_status_enum"
    ]
    assert schema["properties"]["treatment_context"]["properties"]["ortho_k_status"]["properties"]["washout_status"]["enum"] == fragment[
        "washout_status_enum"
    ]
    assert schema["properties"]["treatment_context"]["properties"]["ortho_k_status"]["properties"]["optical_contamination_status"]["enum"] == fragment[
        "optical_contamination_status_enum"
    ]
    assert schema["properties"]["quality_flags"]["items"]["enum"] == fragment["quality_flags_enum"]
    assert QUALITY_FLAGS_BLOCKING.issubset(set(DERIVED_QUALITY_FLAGS))
    assert QUALITY_FLAGS_NONBLOCKING.issubset(set(DERIVED_QUALITY_FLAGS))
