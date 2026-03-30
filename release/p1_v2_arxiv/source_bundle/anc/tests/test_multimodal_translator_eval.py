from __future__ import annotations

import json
from pathlib import Path

import pytest

from myopia_twin.experiments.multimodal_translator_eval import (
    evaluate_multimodal_translator_case,
    evaluate_multimodal_translator_cases,
    evaluate_multimodal_translator_examples_dir,
    load_multimodal_translator_eval_case,
)


ROOT = Path(__file__).resolve().parents[1]
EXAMPLES_DIR = ROOT / "examples" / "multimodal_translator_eval"


def _load(name: str) -> dict[str, object]:
    return load_multimodal_translator_eval_case(EXAMPLES_DIR / name)


def test_examples_directory_yields_clean_pass_report_under_authorized_gate() -> None:
    report = evaluate_multimodal_translator_examples_dir(EXAMPLES_DIR)

    assert report.contract_version == "multimodal-translator-evaluation-v1"
    assert report.gate_status == "authorized_research_only"
    assert report.overall_status == "pass"
    assert len(report.case_results) == 5


def test_valid_choroid_case_stays_inside_allowed_hint_surface_and_mock_freeze_attachment() -> None:
    report = evaluate_multimodal_translator_case(
        _load("valid_choroid_adjudicated_mock_freeze.json"),
        base_dir=EXAMPLES_DIR,
    )

    assert report.case_status == "pass"
    assert report.observed_acceptance == "accepted"
    assert report.translator_status == "supported"
    assert report.allowed_hint_outputs is not None
    assert set(report.allowed_hint_outputs) == {
        "restriction_hints",
        "canonicality_hints",
        "provenance_warnings",
        "quality_warnings",
    }
    assert report.pilot_freeze_status == "adjudicated_mock_freeze"
    assert report.pilot_freeze_attachment_status == "mock_adjudicated_only"
    assert report.provided_modalities == ("choroid_cvi",)
    assert all(report.output_contract_checks.values())


def test_low_confidence_case_still_stays_noninvasive_and_typed() -> None:
    report = evaluate_multimodal_translator_case(
        _load("low_confidence_choroid_case.json"),
        base_dir=EXAMPLES_DIR,
    )

    assert report.case_status == "pass"
    assert report.observed_acceptance == "accepted"
    assert report.translator_status == "low_confidence"
    assert report.allowed_hint_outputs is not None
    assert report.allowed_hint_outputs["restriction_hints"] == []
    assert report.allowed_hint_outputs["quality_warnings"] == ["acquisition_quality_limited"]
    assert report.allowed_hint_outputs["provenance_warnings"] == ["provenance_incomplete"]
    assert report.pilot_freeze_status == "freeze_candidate"
    assert report.pilot_freeze_attachment_status == "blocked"
    assert "pilot_freeze_attachment_blocked" in report.reasons


def test_image_like_case_is_rejected_before_translation() -> None:
    report = evaluate_multimodal_translator_case(
        _load("rejected_image_like_case.json"),
        base_dir=EXAMPLES_DIR,
    )

    assert report.case_status == "pass"
    assert report.observed_acceptance == "rejected"
    assert report.rejection_reason_code == "image_like_payload_not_allowed"
    assert report.translator_status is None
    assert report.allowed_hint_outputs is None
    assert report.output_contract_checks["no_image_parsing"] is True


def test_unknown_translator_case_is_rejected_without_opening_a_new_surface() -> None:
    report = evaluate_multimodal_translator_case(
        _load("rejected_unknown_translator_case.json"),
        base_dir=EXAMPLES_DIR,
    )

    assert report.case_status == "pass"
    assert report.observed_acceptance == "rejected"
    assert report.rejection_reason_code == "KeyError"
    assert report.allowed_hint_outputs is None
    assert report.pilot_freeze_attachment_status == "not_evaluated"


def test_posterior_case_without_freeze_still_keeps_restricted_canonicality_only() -> None:
    report = evaluate_multimodal_translator_case(
        _load("valid_posterior_contour_no_freeze.json"),
        base_dir=EXAMPLES_DIR,
    )

    assert report.case_status == "pass"
    assert report.observed_acceptance == "accepted"
    assert report.translator_status == "supported"
    assert report.allowed_hint_outputs is not None
    assert report.allowed_hint_outputs["restriction_hints"] == []
    assert report.allowed_hint_outputs["canonicality_hints"] == [
        "posterior_contour_requires_structural_claim_review"
    ]
    assert report.pilot_freeze_status is None
    assert report.pilot_freeze_attachment_status == "not_evaluated"


def test_gate_blocking_is_reported_as_blocked_eval(monkeypatch: pytest.MonkeyPatch) -> None:
    from myopia_twin.experiments import multimodal_translator_eval as eval_module

    class _BlockedGate:
        status = "still_deferred"
        authorized_research_only = False

    monkeypatch.setattr(eval_module, "load_multimodal_translator_gate_status", lambda: _BlockedGate())
    result = evaluate_multimodal_translator_case(_load("valid_posterior_contour_no_freeze.json"))

    assert result.case_status == "blocked"
    assert result.rejection_reason_code == "multimodal_gate_not_authorized_research_only"


def test_eval_cases_loader_and_batch_entrypoints_are_json_serializable() -> None:
    cases = [
        _load("valid_choroid_adjudicated_mock_freeze.json"),
        _load("rejected_image_like_case.json"),
    ]
    report = evaluate_multimodal_translator_cases(cases, base_dir=EXAMPLES_DIR)
    payload = report.to_json_dict()

    assert payload["overall_status"] == "pass"
    assert len(payload["case_results"]) == 2
    assert json.loads(json.dumps(payload))
