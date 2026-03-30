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
        "clinical decision support remains blocked under the current context-of-use boundary",
        "pilot-facing data ingestion remains only partial",
        "the current archive-readiness posture remains incomplete",
        "the public software release posture remains blocked",
        "software license is now explicitly frozen as mit",
        "canonical public repository url",
        "truth-status hierarchy for the main claims of this manuscript",
        "clinical decision support, causal treatment ranking, therapeutic superiority, universal transportability, doi-backed public software release, and validated multimodal translation remain outside the present paper",
        "scientific limitations and falsifiers relevant to the present formulation",
    ):
        assert required in text


def test_p1_v2_software_companion_section_keeps_availability_boundary_honest() -> None:
    text = _read("papers/paper1/p1_v2/sections/09_software_companion.tex")

    for required in (
        "governed research-software companion",
        "`version 0.1.0`",
        "the software license is now explicitly frozen as mit",
        "the project does not yet freeze a canonical public repository url or a doi",
        "the current archive-readiness posture remains incomplete",
        "public software release remains blocked",
        "clinical decision support remains blocked",
        "research-only and non-causal",
        "no image parsing, no sidecar-to-parameter inference, no validated translator claim",
        "availability and companion boundary for the governed software materials",
    ):
        assert required in text
