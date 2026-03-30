from __future__ import annotations

import json
from pathlib import Path
from typing import Any


def _repo_root() -> Path:
    return Path(__file__).resolve().parents[3]


def _manifest_path() -> Path:
    return _repo_root() / "docs" / "clinical" / "CLINICAL_RULE_MANIFEST_v1.json"


def _generated_python_path() -> Path:
    return Path(__file__).resolve().parent / "_generated_clinical_rules.py"


def _generated_schema_fragment_path() -> Path:
    return _repo_root() / "data" / "schemas" / "generated" / "clinical_rule_fragments_v1.json"


def load_clinical_rule_manifest() -> dict[str, Any]:
    return json.loads(_manifest_path().read_text(encoding="utf-8"))


def _tuple_literal(values: list[str]) -> str:
    return "(" + ", ".join(repr(item) for item in values) + ("," if len(values) == 1 else "") + ")"


def _frozenset_literal(values: list[str]) -> str:
    return "frozenset({" + ", ".join(repr(item) for item in values) + "})"


def render_generated_python(manifest: dict[str, Any]) -> str:
    enums = manifest["schema_enums"]
    device_provenance = manifest["device_provenance"]
    quality_flags = manifest["quality_flags"]
    return "\n".join(
        [
            "from __future__ import annotations",
            "",
            "# Generated from docs/clinical/CLINICAL_RULE_MANIFEST_v1.json. Do not edit by hand.",
            "",
            f"CLINICAL_RULE_MANIFEST_ID = {manifest['manifest_id']!r}",
            f"CLINICAL_RULE_MANIFEST_VERSION = {manifest['manifest_version']!r}",
            f"CLINICAL_RULE_MANIFEST_PATH = {_manifest_path().relative_to(_repo_root()).as_posix()!r}",
            f"SOURCE_DOCS = {_tuple_literal(manifest['source_docs'])}",
            f"REFRACTION_CLASSES = {_tuple_literal(enums['refraction_classes'])}",
            f"CYCLOPLEGIA_STATUSES = {_tuple_literal(enums['cycloplegia_statuses'])}",
            f"CANONICAL_DEVIATION_REASONS = {_tuple_literal(enums['canonical_deviation_reasons'])}",
            f"DEVICE_ROLES = {_tuple_literal(enums['device_roles'])}",
            f"HARMONIZATION_STATUSES = {_tuple_literal(enums['harmonization_statuses'])}",
            f"ORTHO_K_WASHOUT_STATUSES = {_tuple_literal(enums['washout_statuses'])}",
            f"ORTHO_K_OPTICAL_CONTAMINATION_STATUSES = {_tuple_literal(enums['optical_contamination_statuses'])}",
            f"REQUIRED_DEVICE_METADATA_FIELDS = {_tuple_literal(device_provenance['required_metadata_fields'])}",
            f"DEVICE_ROLE_COVERAGE_FLAGS = {_tuple_literal(device_provenance['role_coverage_flags'])}",
            f"DERIVED_QUALITY_FLAGS = {_tuple_literal(quality_flags['derived'])}",
            f"QUALITY_FLAGS_BLOCKING = {_frozenset_literal(quality_flags['blocking'])}",
            f"QUALITY_FLAGS_NONBLOCKING = {_frozenset_literal(quality_flags['nonblocking'])}",
            "",
        ]
    )


def render_schema_fragment(manifest: dict[str, Any]) -> dict[str, Any]:
    enums = manifest["schema_enums"]
    return {
        "manifest_id": manifest["manifest_id"],
        "manifest_version": manifest["manifest_version"],
        "manifest_path": _manifest_path().relative_to(_repo_root()).as_posix(),
        "patient_longitudinal": {
            "canonical_deviation_reason_enum": [None, *enums["canonical_deviation_reasons"]],
            "device_role_enum": list(enums["device_roles"]),
            "harmonization_status_enum": list(enums["harmonization_statuses"]),
            "washout_status_enum": list(enums["washout_statuses"]),
            "optical_contamination_status_enum": list(enums["optical_contamination_statuses"]),
        },
        "pilot_visit": {
            "canonical_deviation_reason_enum": [None, *enums["canonical_deviation_reasons"]],
            "device_role_enum": list(enums["device_roles"]),
            "harmonization_status_enum": list(enums["harmonization_statuses"]),
            "washout_status_enum": list(enums["washout_statuses"]),
            "optical_contamination_status_enum": list(enums["optical_contamination_statuses"]),
            "quality_flags_enum": list(manifest["quality_flags"]["derived"]),
        },
    }


def generate_clinical_rule_assets() -> tuple[Path, Path]:
    manifest = load_clinical_rule_manifest()
    python_path = _generated_python_path()
    schema_fragment_path = _generated_schema_fragment_path()
    schema_fragment_path.parent.mkdir(parents=True, exist_ok=True)

    python_path.write_text(render_generated_python(manifest), encoding="utf-8")
    schema_fragment_path.write_text(
        json.dumps(render_schema_fragment(manifest), indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    return python_path, schema_fragment_path


def main() -> int:
    python_path, schema_fragment_path = generate_clinical_rule_assets()
    print(f"wrote {python_path}")
    print(f"wrote {schema_fragment_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
