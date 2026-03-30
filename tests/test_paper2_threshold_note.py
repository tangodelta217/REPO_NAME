from __future__ import annotations

from myopia_twin.report.paper2_threshold_note import build_paper2_threshold_note

from tests.test_paper2_acceptance_snapshot import _build_snapshot, _fixture_dirs


def test_paper2_threshold_note_includes_freeze_denominator_and_blocked_state(tmp_path) -> None:
    freeze_dir, analysis_dir = _fixture_dirs(tmp_path)
    snapshot = _build_snapshot(freeze_dir, analysis_dir)

    note = build_paper2_threshold_note(snapshot)

    assert "freeze-001" in note
    assert "docs/research/PAPER2_PILOT_ANALYSIS_PLAN_v1.md" in note
    assert "docs/research/PAPER2_THRESHOLD_UNLOCK_MATRIX_v1.csv" in note
    assert "denominator_exact: `3`" in note
    assert "candidate_only_pending_governance" in note
    assert "evidence_state: `evaluable`" in note
    assert "schema_id=paper2.ranking_stability_table.schema" in note
    assert "lineage_contract_id=paper2.acceptance_lineage.v1" in note
    assert "research_use_only_unapproved_pending_governance_not_validated_for_care" in note
