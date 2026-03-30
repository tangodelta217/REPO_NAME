from __future__ import annotations

from pathlib import Path

from myopia_twin.governance import (
    MULTIMODAL_TRANSLATOR_GATE_STATUS_PATH,
    blocker_status,
    context_of_use_entry,
    load_multimodal_translator_gate_status,
    load_multimodal_translator_gate_status_json,
    multimodal_raw_translator_authorized,
    multimodal_raw_translator_status,
    multimodal_translator_type_allowed,
    optional_research_layers_unblocked,
)


_REPO_ROOT = Path(__file__).resolve().parents[1]


def _assert_repo_paths_exist(paths: list[str]) -> None:
    for value in paths:
        assert (_REPO_ROOT / value).exists(), value


def test_multimodal_gate_status_loads_and_authorizes_bounded_research_only_translator() -> None:
    payload = load_multimodal_translator_gate_status_json()
    status = load_multimodal_translator_gate_status()

    assert MULTIMODAL_TRANSLATOR_GATE_STATUS_PATH.exists()
    assert payload["contract_version"] == "multimodal-translator-gate-status-v2"
    assert payload["supersedes"]["prior_status"] == "defer_until_traceability"
    assert status.prior_status == "defer_until_traceability"
    assert status.status == "authorized_research_only"
    assert multimodal_raw_translator_status() == "authorized_research_only"
    assert multimodal_raw_translator_authorized() is True
    assert status.next_recommended_action == "P025_OPTIONAL_MULTIMODAL_RAW_TRANSLATOR_IMPLEMENTATION_V2"


def test_multimodal_gate_decision_stays_aligned_with_posture_and_context_boundaries() -> None:
    payload = load_multimodal_translator_gate_status_json()
    pilot = context_of_use_entry("COU_PILOT_DATA_INGESTION")

    assert optional_research_layers_unblocked() is True
    assert blocker_status("B04")["current_severity"] == "none"
    assert blocker_status("B05")["current_severity"] == "none"
    assert pilot["status"] == "partial"
    assert "no_adjudicated_canonical_pilot_freeze" in pilot["remaining_blockers"]
    assert "COU_PILOT_DATA_INGESTION_remains_partial_with_human_review" in payload[
        "remaining_missing_preconditions"
    ]
    assert "no_adjudicated_canonical_pilot_freeze" in payload["remaining_missing_preconditions"]


def test_multimodal_gate_allows_only_bounded_translator_types_and_outputs() -> None:
    payload = load_multimodal_translator_gate_status_json()
    status = load_multimodal_translator_gate_status()

    assert multimodal_translator_type_allowed("summarized_sidecar_only") is True
    assert multimodal_translator_type_allowed("raw_light_only") is True
    assert multimodal_translator_type_allowed("no_image_parsing") is True
    assert multimodal_translator_type_allowed("no_parameter_inference_from_sidecars") is True
    assert multimodal_translator_type_allowed("image_parsing_allowed") is False

    assert "restriction_hints" in status.allowed_outputs
    assert "canonicality_hints" in status.allowed_outputs
    assert "core_parameter_estimates" in status.prohibited_outputs
    assert "sidecar_to_core_parameter_inference" in status.prohibited_outputs
    assert "research_only_label_required" in status.required_runtime_boundaries
    assert "non_causal_label_required" in status.required_runtime_boundaries
    assert status.preferred_first_examples == (
        "summarized_choroid_oct_sidecar",
        "summarized_posterior_contour_sidecar",
    )

    _assert_repo_paths_exist(payload["supporting_machine_readable_sources"])
    _assert_repo_paths_exist(payload["supporting_human_readable_sources"])


def test_multimodal_gate_records_partial_supersession_without_claiming_validation_or_clinical_use() -> None:
    status = load_multimodal_translator_gate_status()

    assert status.supersession_reading == "materially_superseded_for_bounded_research_only_translators"
    assert "pilot_freeze_absent" in status.open_residuals_after_gate_open
    assert "transportability_unverified" in status.open_residuals_after_gate_open
    assert "external_validation_absent" in status.open_residuals_after_gate_open
    assert "COU_CLINICAL_DECISION_SUPPORT_blocked" in status.open_residuals_after_gate_open
