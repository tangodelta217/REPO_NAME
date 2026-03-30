from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from myopia_twin.governance.prior_traceability import (
    PRIMARY_PROVENANCE_PATH,
    get_prior_traceability_entry,
    load_frozen_population_provenance,
    load_frozen_population_provenance_json,
    required_prior_traceability_fields,
    resolve_prior_provenance_path,
)
from myopia_twin.population.frozen import frozen_population_layer_v1


PRIOR_PATH = Path("data/priors/frozen_population_v1.json")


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


def test_prior_traceability_prefers_new_canonical_manifest() -> None:
    assert resolve_prior_provenance_path() == PRIMARY_PROVENANCE_PATH
    manifest = load_frozen_population_provenance()
    assert manifest.contract_version == "frozen-population-provenance-v1"
    assert manifest.legacy_compat_file == "data/priors/frozen_population_v1.provenance.json"


def test_prior_traceability_entries_cover_all_scientific_leaves() -> None:
    prior_payload = _load_json(PRIOR_PATH)
    provenance_payload = load_frozen_population_provenance_json()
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


def test_prior_traceability_required_fields_and_units_are_closed() -> None:
    payload = load_frozen_population_provenance_json()
    required = set(required_prior_traceability_fields())
    assert payload["time_base"]["delta_t_months"] == 1.0
    assert payload["time_base"]["design_source"]["path"] == "spec/MATH_MODEL_v2.md"

    entries_by_name = {entry["parameter_name"]: entry for entry in payload["entries"]}
    for entry in payload["entries"]:
        assert required.issubset(entry), entry["parameter_name"]
        assert entry["truth_status"] in {"evidence_established", "working_hypothesis", "design_choice", "speculation"}
        assert "design_source" in entry or "evidence_source" in entry

    assert entries_by_name["reference.g_em_family"]["units"] == "mm/month"
    assert entries_by_name["nominal_population.beta_C_signature"]["units"] == "dimensionless"
    assert entries_by_name["nominal_population.optical_nuisance_scale_D"]["units"] == "D"
    assert (
        "absolute clinical efficacy"
        in entries_by_name["nominal_population.beta_C_signature"]["uncertainty_note"]
    )


def test_prior_traceability_lookup_returns_expected_entry() -> None:
    entry = get_prior_traceability_entry("beta_C_sensitivity_library.weak_ranked_structural")
    assert entry.truth_status == "working_hypothesis"
    assert entry.units == "dimensionless"
    assert entry.design_source is not None
    assert entry.design_source.path == "spec/POPULATION_LAYER_v1.md"


def test_frozen_population_json_matches_runtime_export() -> None:
    expected = _json_roundtrip(frozen_population_layer_v1().to_json_dict())
    observed = _load_json(PRIOR_PATH)
    assert observed == expected
