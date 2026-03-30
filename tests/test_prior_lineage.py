from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from myopia_twin.governance.prior_lineage import (
    FROZEN_POPULATION_LINEAGE_PATH,
    FROZEN_RUNTIME_TERMS_LINEAGE_PATH,
    all_prior_lineage_entries,
    get_prior_lineage_entry,
    load_frozen_population_lineage,
    load_frozen_population_lineage_json,
    load_frozen_runtime_terms_lineage,
    load_frozen_runtime_terms_lineage_json,
    required_prior_lineage_fields,
)


PRIOR_PATH = Path("data/priors/frozen_population_v1.json")


def _load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def _flatten_leaf_pointers(value: Any, prefix: str = "") -> dict[str, Any]:
    if isinstance(value, dict):
        flattened: dict[str, Any] = {}
        for key, item in value.items():
            child_prefix = f"{prefix}/{key}"
            flattened.update(_flatten_leaf_pointers(item, child_prefix))
        return flattened
    if isinstance(value, list):
        flattened: dict[str, Any] = {}
        for index, item in enumerate(value):
            child_prefix = f"{prefix}/{index}"
            flattened.update(_flatten_leaf_pointers(item, child_prefix))
        return flattened
    return {prefix: value}


def test_prior_lineage_manifests_load_and_share_required_fields() -> None:
    assert FROZEN_POPULATION_LINEAGE_PATH.exists()
    assert FROZEN_RUNTIME_TERMS_LINEAGE_PATH.exists()

    population = load_frozen_population_lineage()
    runtime = load_frozen_runtime_terms_lineage()

    assert population.contract_version == "frozen-population-lineage-v1"
    assert runtime.contract_version == "frozen-runtime-terms-lineage-v1"
    assert required_prior_lineage_fields() == population.required_entry_fields
    assert required_prior_lineage_fields() == runtime.required_entry_fields


def test_population_lineage_covers_all_frozen_population_scientific_leaves() -> None:
    prior_payload = _load_json(PRIOR_PATH)
    lineage_payload = load_frozen_population_lineage_json()
    leaves = _flatten_leaf_pointers(prior_payload)
    ignored = {"/version", "/scope"}
    scientific_leaves = {
        pointer for pointer in leaves if pointer not in ignored and not pointer.startswith("/notes")
    }

    covered: set[str] = set()
    for entry in lineage_payload["entries"]:
        covered.add(entry["symbol_or_json_path"])
        for pointer in entry.get("alias_json_paths", []):
            covered.add(pointer)

    missing = sorted(pointer for pointer in scientific_leaves if pointer not in covered)
    assert not missing, missing


def test_population_lineage_entries_close_units_time_basis_and_design_status() -> None:
    required = set(required_prior_lineage_fields())
    payload = load_frozen_population_lineage_json()

    for entry in payload["entries"]:
        assert required.issubset(entry), entry["symbol_or_json_path"]
        assert entry["units"]
        assert entry["time_basis"]
        assert entry["runtime_consumers"]
        assert entry["canonical_reading"]
        assert entry["forbidden_reading"]
        assert entry["source_ref_or_design_ref"]["path"]
        if entry["statement_class"] == "design_choice":
            assert entry["evidence_backing_status"] == "design_choice_not_evidence_backed"

    sample = {entry["semantic_name"]: entry for entry in payload["entries"]}
    assert sample["nominal_population.rho_C"]["units"] == "dimensionless"
    assert sample["nominal_population.rho_C"]["time_basis"] == "dimensionless_discrete_monthly_persistence"
    assert sample["reference.se_keratometry_slope_D_per_D"]["units"] == "D/D"
    assert sample["child_parameter_box.q_eff_max_per_month"]["units"] == "1/month"


def test_runtime_terms_lineage_covers_expected_non_population_terms() -> None:
    payload = load_frozen_runtime_terms_lineage_json()
    observed = {entry["symbol_or_json_path"] for entry in payload["entries"]}
    expected = {
        "Delta",
        "MONTHS_PER_YEAR",
        "CANONICAL_TIME_STEP_YEARS",
        "x_t_state_order",
        "u_t_control_order",
        "m_i_assimilation_rule",
        "a_{i,k}_interpolation_rule",
        "K_{i,k}_piecewise_constant_rule",
        "K_t_missing_fallback_rule",
        "mu_t_law",
        "C_0_closed_form",
        "SE_observation_map",
        "structural_velocity_floor_mm_per_month",
    }
    assert observed == expected


def test_runtime_terms_entries_close_units_time_basis_and_readings() -> None:
    required = set(required_prior_lineage_fields())
    payload = load_frozen_runtime_terms_lineage_json()

    for entry in payload["entries"]:
        assert required.issubset(entry), entry["symbol_or_json_path"]
        assert entry["units"]
        assert entry["time_basis"]
        assert entry["runtime_consumers"]
        assert entry["canonical_reading"]
        assert entry["forbidden_reading"]
        assert entry["source_ref_or_design_ref"]["path"]

    entries = {entry["symbol_or_json_path"]: entry for entry in payload["entries"]}
    assert entries["Delta"]["current_value"] == 1.0
    assert entries["MONTHS_PER_YEAR"]["current_value"] == 12.0
    assert entries["structural_velocity_floor_mm_per_month"]["current_value"] == 0.0
    assert entries["u_t_control_order"]["current_value"] == [
        "atropine",
        "spectacles",
        "soft_contact",
        "orthokeratology",
        "environment",
    ]


def test_prior_lineage_lookup_supports_population_aliases_and_runtime_terms() -> None:
    alias_entry = get_prior_lineage_entry("/nominal_population/reference/age_min_years")
    assert alias_entry.symbol_or_json_path == "/reference/age_min_years"
    assert alias_entry.current_value == 6.0

    delta_entry = get_prior_lineage_entry("Delta")
    assert delta_entry.units == "month"
    assert delta_entry.time_basis == "per_internal_monthly_step"

    control_entry = get_prior_lineage_entry("canonical_control_order")
    assert control_entry.symbol_or_json_path == "u_t_control_order"


def test_combined_prior_lineage_exposes_expected_entry_count() -> None:
    entries = all_prior_lineage_entries()
    assert len(entries) == 59
