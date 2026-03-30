from __future__ import annotations

from pathlib import Path
import re


REPO_ROOT = Path(__file__).resolve().parents[1]


def _read(path: str) -> str:
    text = (REPO_ROOT / path).read_text(encoding="utf-8")
    return re.sub(r"\\texttt\{([^}]+)\}", r"`\1`", text)


def test_p1_v2_main_integrates_appendix_inputs_and_appendix_mode() -> None:
    main = _read("papers/paper1/p1_v2/P1_v2_main.tex")

    assert "\\appendix" in main
    assert "\\input{sections/10_appendix_proofs.tex}" in main
    assert "\\input{sections/11_appendix_artifacts.tex}" in main
    assert "\\input{sections/12_appendix_crosswalk.tex}" in main


def test_p1_v2_appendices_define_labels_and_short_vs_extended_boundaries() -> None:
    proofs = _read("papers/paper1/p1_v2/sections/10_appendix_proofs.tex").lower()
    artifacts = _read("papers/paper1/p1_v2/sections/11_appendix_artifacts.tex").lower()
    crosswalk = _read("papers/paper1/p1_v2/sections/12_appendix_crosswalk.tex").lower()

    assert "\\label{app:proofs}" in proofs
    assert "proposition 6 (operational conjecture)" in proofs
    assert "the sketch labels are not shorthand for closed general theorems" in proofs
    assert "this appendix is the short manuscript version" in proofs
    assert "extended derivation surface remains" in proofs
    assert "they may strengthen exposition, but they do not elevate any proposition above the frozen proof-status labels listed here" in proofs

    assert "\\label{app:artifacts}" in artifacts
    assert "short in-manuscript version" in artifacts
    assert "extended companion version" in artifacts
    assert "`metadata_ready_not_archivable`" in artifacts
    assert "`release_candidate_blocked`" in artifacts
    assert "the machine-readable archive- and release-status records" in artifacts

    assert "\\label{app:crosswalk}" in crosswalk
    assert "compact crosswalk summary" in crosswalk
    assert "the full governed crosswalk remains external to the main manuscript" in crosswalk
    assert "repository-specific anchors, executable checks, residual risks" in crosswalk


def test_p1_v2_main_text_references_appendices() -> None:
    inferential = _read("papers/paper1/p1_v2/sections/05_inferential_boundary.tex")
    discussion = _read("papers/paper1/p1_v2/sections/08_discussion.tex")
    companion = _read("papers/paper1/p1_v2/sections/09_software_companion.tex")

    assert "Appendix~\\ref{app:proofs}" in inferential
    assert "Appendix~\\ref{app:artifacts}" in discussion
    assert "Appendix~\\ref{app:crosswalk}" in discussion
    assert "Appendix~\\ref{app:artifacts}" in companion
