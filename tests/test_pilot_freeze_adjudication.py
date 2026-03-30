from __future__ import annotations

import json
from pathlib import Path

from myopia_twin.io.pilot_freeze_adjudication import (
    adjudicate_pilot_freeze_payload,
    load_pilot_freeze_adjudication_policy,
    load_pilot_freeze_mock_request,
)


ROOT = Path(__file__).resolve().parents[1]


def _example_dir() -> Path:
    return ROOT / "examples" / "pilot_freeze_mock"


def _load_json(path: Path) -> dict[str, object]:
    return json.loads(path.read_text(encoding="utf-8"))


def test_pilot_freeze_policy_contract_covers_required_statuses_and_suitability() -> None:
    payload = load_pilot_freeze_adjudication_policy()

    assert payload["contract_version"] == "pilot-freeze-adjudication-v1"
    assert set(payload["status_vocabulary"]) == {
        "no_freeze",
        "freeze_candidate",
        "adjudicated_mock_freeze",
        "blocked",
    }
    assert payload["suitability_rules"]["freeze_candidate"]["multimodal_translator_research_only_attachment"] == "blocked"
    assert payload["suitability_rules"]["adjudicated_mock_freeze"]["pilot_ingestion"] == "mock_adjudicated_only"


def test_mock_request_loader_resolves_site_opening_request() -> None:
    request = load_pilot_freeze_mock_request(_example_dir() / "adjudicated_mock_freeze_example.json")

    assert request["site_opening_request"]["expected_verdict"] == "site_opening_pass"
    assert request["site_opening_request"]["pilot_site_packet"]["site_id"] == "SITE-TEMPLATE-01"


def test_adjudicated_mock_freeze_example_yields_clean_status() -> None:
    request = load_pilot_freeze_mock_request(_example_dir() / "adjudicated_mock_freeze_example.json")

    report = adjudicate_pilot_freeze_payload(request)

    assert report.status == request["expected_status"]
    assert report.blocking_criteria == ()
    assert report.partial_criteria == ()
    assert report.suitability["pilot_ingestion"] == "mock_adjudicated_only"
    assert report.suitability["multimodal_translator_research_only_attachment"] == "mock_adjudicated_only"


def test_freeze_candidate_example_remains_candidate_only() -> None:
    request = load_pilot_freeze_mock_request(_example_dir() / "freeze_candidate_example.json")

    report = adjudicate_pilot_freeze_payload(request)

    assert report.status == request["expected_status"]
    assert "site_opening_status" in report.partial_criteria
    assert report.suitability["pilot_ingestion"] == "candidate_only"
    assert report.suitability["multimodal_translator_research_only_attachment"] == "blocked"


def test_blocked_freeze_example_remains_blocked() -> None:
    request = load_pilot_freeze_mock_request(_example_dir() / "blocked_freeze_example.json")

    report = adjudicate_pilot_freeze_payload(request)

    assert report.status == request["expected_status"]
    assert "site_opening_status" in report.blocking_criteria
    assert report.suitability["pilot_ingestion"] == "blocked"


def test_no_freeze_status_is_available_without_review_request() -> None:
    request = _load_json(_example_dir() / "adjudicated_mock_freeze_example.json")
    request["freeze_decision_requested"] = False

    report = adjudicate_pilot_freeze_payload(request)

    assert report.status == "no_freeze"
    assert report.suitability["pilot_ingestion"] == "not_applicable"
