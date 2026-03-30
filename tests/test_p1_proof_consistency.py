from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
APPENDIX_MD = ROOT / "docs" / "research" / "P1_PROOF_APPENDIX_v1.md"
APPENDIX_TEX = ROOT / "papers" / "paper1" / "manuscript" / "P1_PROOF_APPENDIX_v1.tex"
DECISION_MD = ROOT / "papers" / "paper1" / "submission" / "P1_PROOF_STATUS_EDITORIAL_DECISION_v1.md"


def test_p1_proof_appendix_markdown_exists_with_expected_statuses() -> None:
    text = APPENDIX_MD.read_text(encoding="utf-8")

    assert APPENDIX_MD.exists()
    assert "Proposition 1 (`proved`)" in text
    assert "Proposition 2 (`proved`)" in text
    assert "Proposition 3 (`proof sketch`)" in text
    assert "Proposition 4 (`proved`)" in text
    assert "Proposition 5 (`proof sketch`)" in text
    assert "Proposition 6 (`operational conjecture`)" in text


def test_p1_proof_appendix_keeps_core_formulas_and_boundaries_explicit() -> None:
    text = APPENDIX_MD.read_text(encoding="utf-8")

    assert "g_{em}(a_t)+\\mu_t-C_t \\ge 0" in text
    assert "\\rho_C^t |C_0|" in text
    assert "\\frac{1-\\rho_N^t}{1-\\rho_N}\\kappa_N\\|\\beta_N\\|_1" in text
    assert "\\mathcal{F}(Y_{0:T})" in text
    assert "\\beta_N^{OK} \\neq 0" in text
    assert "not promoted to `proved` or `theorem`" in text


def test_p1_proof_appendix_tex_snippet_matches_governed_status_summary() -> None:
    text = APPENDIX_TEX.read_text(encoding="utf-8")

    assert APPENDIX_TEX.exists()
    assert "Proposition 1: \\texttt{proved}" in text
    assert "Proposition 2: \\texttt{proved}" in text
    assert "Proposition 3: \\texttt{proof sketch}" in text
    assert "Proposition 4: \\texttt{proved}" in text
    assert "Proposition 5: \\texttt{proof sketch}" in text
    assert "Proposition 6: \\texttt{operational conjecture}" in text
    assert "\\mathcal{F}(Y_{0:T})" in text
    assert "\\beta_N^{OK} \\neq 0" in text


def test_p1_proof_status_editorial_decision_exists_and_keeps_non_inflated_labels() -> None:
    text = DECISION_MD.read_text(encoding="utf-8")

    assert DECISION_MD.exists()
    assert "Point 3 is editorially closed." in text
    assert "Proposition 1, Proposition 2, and Proposition 4 as `proved`" in text
    assert "Proposition 3 and Proposition 5 as `proof sketch`" in text
    assert "Proposition 6 as `operational conjecture`" in text
    assert "do not promote Proposition 3 to `proved`" in text
    assert "do not promote Proposition 5 to `proved`" in text
    assert "Proposition 6 remains `operational conjecture` and is explicitly not a theorem." in text
