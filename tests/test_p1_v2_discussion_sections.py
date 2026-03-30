from __future__ import annotations

from pathlib import Path
import re


REPO_ROOT = Path(__file__).resolve().parents[1]


def _read(path: str) -> str:
    text = (REPO_ROOT / path).read_text(encoding="utf-8")
    normalized = re.sub(r"\\texttt\{([^}]+)\}", r"`\1`", text)
    return normalized.lower()


def test_p1_v2_discussion_section_tracks_truth_status_and_external_blockers() -> None:
    text = _read("papers/paper1/p1_v2/sections/08_discussion.tex")

    for required in (
        "the companion artifacts do not alter the equations",
        "what they add is auditability",
        "`cou_clinical_decision_support` remains blocked",
        "`cou_pilot_data_ingestion` remains only `partial`",
        "`archive_readiness_status_v1.json` remains `metadata_ready_not_archivable`",
        "`public_release_candidate_status_v1.json` remains `release_candidate_blocked`",
        "absence of a frozen software license",
        "canonical public repository url",
        "truth-status framework for the main claims of `p1_v2`",
        "clinical decision support, causal treatment ranking, therapeutic superiority, universal transportability, doi-backed public software release, and validated multimodal translation remain outside the present paper",
        "claims boundary and falsifier alignment for `p1_v2`",
    ):
        assert required in text


def test_p1_v2_software_companion_section_keeps_availability_boundary_honest() -> None:
    text = _read("papers/paper1/p1_v2/sections/09_software_companion.tex")

    for required in (
        "governed research-software companion",
        "`version 0.1.0`",
        "the repo does not yet freeze a canonical public repository url, an explicit software license, or a doi",
        "`metadata_ready_not_archivable`",
        "`release_candidate_blocked`",
        "`cou_clinical_decision_support` remains blocked",
        "`research_only` and `non_causal`",
        "no image parsing, no sidecar-to-parameter inference, no validated translator claim",
        "software companion and availability boundary for `p1_v2`",
    ):
        assert required in text
