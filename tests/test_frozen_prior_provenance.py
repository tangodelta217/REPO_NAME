from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from myopia_twin.population.frozen import frozen_population_layer_v1


PRIOR_PATH = Path("data/priors/frozen_population_v1.json")
PROVENANCE_PATH = Path("data/priors/frozen_population_v1.provenance.json")


def _load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def _json_roundtrip(value: Any) -> Any:
    return json.loads(json.dumps(value, ensure_ascii=False, sort_keys=True))


def _flatten_leaf_pointers(value: Any, prefix: str = "") -> dict[str, Any]:
    if isinstance(value, dict):
        flattened: dict[str, Any] = {}
        for key, item in value.items():
            child_prefix = f"{prefix}/{key}"
            flattened.update(_flatten_leaf_pointers(item, child_prefix))
        return flattened
    if isinstance(value, list):
        if all(not isinstance(item, (dict, list)) for item in value):
            return {prefix: value}
        flattened = {}
        for index, item in enumerate(value):
            child_prefix = f"{prefix}/{index}"
            flattened.update(_flatten_leaf_pointers(item, child_prefix))
        return flattened
    return {prefix: value}


def test_frozen_population_json_matches_runtime_export() -> None:
    expected = _json_roundtrip(frozen_population_layer_v1().to_json_dict())
    observed = _load_json(PRIOR_PATH)
    assert observed == expected


def test_provenance_entries_cover_all_scientific_leaves_of_frozen_population_json() -> None:
    prior_payload = _load_json(PRIOR_PATH)
    provenance_payload = _load_json(PROVENANCE_PATH)
    leaves = _flatten_leaf_pointers(prior_payload)
    ignored = {"/version", "/scope", "/notes"}
    scientific_leaves = {pointer for pointer in leaves if pointer not in ignored}

    covered: set[str] = set()
    for entry in provenance_payload["entries"]:
        json_pointer = entry["json_pointer"]
        if isinstance(json_pointer, str) and json_pointer.startswith("/"):
            covered.add(json_pointer)
        for pointer in entry.get("source_json_pointers", []):
            covered.add(pointer)

    missing = sorted(pointer for pointer in scientific_leaves if pointer not in covered)
    assert not missing, missing


def test_provenance_entries_expose_required_fields_and_closed_units() -> None:
    provenance_payload = _load_json(PROVENANCE_PATH)
    required_fields = {
        "parameter_name",
        "json_pointer",
        "role",
        "units",
        "model_time_base",
        "source_type",
        "citation_key",
        "evidence_strength",
        "rationale",
        "uncertainty",
        "why_frozen_now",
        "statement_class",
    }
    valid_statement_classes = {
        "established_evidence",
        "working_hypothesis",
        "design_choice",
        "speculation",
    }
    valid_evidence_strength = {"high", "moderate", "low", "todo"}
    valid_source_types = {
        "operating_point_freeze",
        "derived_family",
        "serialization_alias",
        "sensitivity_library",
    }

    entries_by_name = {entry["parameter_name"]: entry for entry in provenance_payload["entries"]}

    for entry in provenance_payload["entries"]:
        assert required_fields.issubset(entry.keys()), entry["parameter_name"]
        assert entry["statement_class"] in valid_statement_classes
        assert entry["evidence_strength"] in valid_evidence_strength
        assert entry["source_type"] in valid_source_types
        assert entry["model_time_base"] == "discrete_monthly_delta_t_1_month"

    assert provenance_payload["model_time_base"]["delta_t_months"] == 1.0
    assert entries_by_name["reference.g_em_family"]["units"] == "mm/month"
    assert entries_by_name["nominal_population.rho_C"]["units"] == "dimensionless"
    assert entries_by_name["nominal_population.rho_N"]["units"] == "dimensionless"
    assert entries_by_name["child_parameter_box.q_eff_min_per_month"]["units"] == "1/month"
    assert entries_by_name["child_parameter_box.q_eff_max_per_month"]["units"] == "1/month"
    assert entries_by_name["child_parameter_box.response_gain_max_mm_per_month"]["units"] == "mm/month"
    assert entries_by_name["reference.n_ref_family"]["units"] == "D"
    assert entries_by_name["nominal_population.beta_N_signature"]["units"] == "dimensionless"
    assert entries_by_name["nominal_population.beta_C_signature"]["units"] == "dimensionless"
    assert "absolute clinical efficacy" in entries_by_name["nominal_population.beta_C_signature"]["uncertainty"]


def test_provenance_manifest_links_present_research_note() -> None:
    provenance_payload = _load_json(PROVENANCE_PATH)
    citation_registry = provenance_payload["citation_registry"]
    note_entry = citation_registry["frozen_prior_provenance_v1_note"]
    assert note_entry["path"] == "docs/research/FROZEN_PRIOR_PROVENANCE_v1.md"
    assert note_entry["status"] == "present_in_repo"
    assert provenance_payload["open_todos"] == []
