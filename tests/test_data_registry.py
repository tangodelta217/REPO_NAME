from __future__ import annotations

from pathlib import Path

from myopia_twin.data_registry import validate_registry_file
from myopia_twin.data_registry.placeholders import OPEN_DATASET_ADAPTERS


REPO_ROOT = Path(__file__).resolve().parents[1]
REGISTRY_PATH = REPO_ROOT / "data" / "external" / "registry.yaml"


def test_registry_file_validates_and_contains_expected_entries() -> None:
    registry = validate_registry_file(REGISTRY_PATH, repo_root=REPO_ROOT)

    expected_ids = {
        "aces_anyang_childhood_eye_study",
        "generation_r_rotterdam_cohort",
        "dims_36m_open_raw_target",
        "mass_spain_collaboration_target",
        "scorm_singapore_myopia_cohort",
        "blink_bifocal_lenses_in_nearsighted_kids",
        "roam_oct_longitudinal",
        "real_study",
        "gtes_derived_open_physiological_growth",
    }
    assert {entry.dataset_id for entry in registry.entries} == expected_ids


def test_open_entries_have_placeholder_contracts_and_schema_files() -> None:
    registry = validate_registry_file(REGISTRY_PATH, repo_root=REPO_ROOT)
    open_entries = [entry for entry in registry.entries if entry.access_type == "open"]

    assert [entry.dataset_id for entry in open_entries] == ["gtes_derived_open_physiological_growth"]
    entry = open_entries[0]
    assert entry.dataset_id in OPEN_DATASET_ADAPTERS
    assert entry.open_dataset_contract.adapter_status == "placeholder_ready"
    assert entry.open_dataset_contract.schema_status == "placeholder_ready"
    assert (REPO_ROOT / entry.open_dataset_contract.schema_placeholder_path).exists()


def test_aces_entry_has_placeholder_adapter_contract_ready_now() -> None:
    registry = validate_registry_file(REGISTRY_PATH, repo_root=REPO_ROOT)
    aces = registry.entry_by_id("aces_anyang_childhood_eye_study")

    assert aces.adapter_contract.adapter_status == "placeholder_ready"
    assert aces.adapter_contract.schema_status == "placeholder_ready"
    assert aces.adapter_contract.adapter_placeholder_module == "myopia_twin.external.aces_adapter"
    assert (REPO_ROOT / aces.adapter_contract.schema_placeholder_path).exists()
    assert (REPO_ROOT / aces.adapter_contract.ingestion_doc_path).exists()


def test_generation_r_entry_has_validation_only_placeholder_contract_ready_now() -> None:
    registry = validate_registry_file(REGISTRY_PATH, repo_root=REPO_ROOT)
    generation_r = registry.entry_by_id("generation_r_rotterdam_cohort")

    assert generation_r.access_type == "collaboration"
    assert generation_r.adapter_contract.adapter_status == "placeholder_ready"
    assert generation_r.adapter_contract.schema_status == "placeholder_ready"
    assert generation_r.adapter_contract.adapter_placeholder_module == "myopia_twin.external.generation_r_adapter"
    assert (REPO_ROOT / generation_r.adapter_contract.schema_placeholder_path).exists()
    assert (REPO_ROOT / generation_r.adapter_contract.ingestion_doc_path).exists()


def test_dims_target_is_not_treated_as_verified_public_raw_release() -> None:
    registry = validate_registry_file(REGISTRY_PATH, repo_root=REPO_ROOT)
    dims = registry.entry_by_id("dims_36m_open_raw_target")

    assert dims.access_type == "on_request"
    assert "not verified" in dims.curation_notes.lower()


def test_docs_present_registry_and_priority_recommendation() -> None:
    registry_doc = (REPO_ROOT / "docs" / "data" / "REAL_DATA_REGISTRY.md").read_text(encoding="utf-8")
    priority_doc = (REPO_ROOT / "docs" / "data" / "DATASET_PRIORITY_RANKING.md").read_text(encoding="utf-8")

    assert "ACES / Anyang Childhood Eye Study" in registry_doc
    assert "Generation R" in registry_doc
    assert "GTES-derived open physiological growth dataset" in registry_doc
    assert "debería buscar **ACES**" in priority_doc
