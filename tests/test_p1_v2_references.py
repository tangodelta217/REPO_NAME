from __future__ import annotations

from pathlib import Path
import re


REPO_ROOT = Path(__file__).resolve().parents[1]


def _read(path: str) -> str:
    text = (REPO_ROOT / path).read_text(encoding="utf-8")
    return re.sub(r"\\texttt\{([^}]+)\}", r"`\1`", text)


def test_p1_v2_main_uses_references_section_file() -> None:
    main = _read("papers/paper1/p1_v2/P1_v2_main.tex")

    assert "\\input{sections/13_references.tex}" in main
    assert "\\section*{References}" not in main


def test_p1_v2_references_section_freezes_no_inline_cites_policy() -> None:
    refs = _read("papers/paper1/p1_v2/sections/13_references.tex").lower()

    for required in (
        "currently emits no inline bibliographic commands",
        "no generated journal-style bibliography",
        "no longer carries inherited references from `arxiv v1` unless they are explicitly cited in the present source",
        "does not invent a new `.bib` file or new citation keys",
        "papers/paper1/sources/p1_source_map.md",
        "papers/paper1/sources/p1_reference_gap_audit.md",
        "papers/paper1/sources/p1_reference_style_notes.md",
        "papers/common/reference_policy.md",
        "repo-internal documents referenced in this manuscript are not cited here as external clinical evidence",
        "must not reintroduce uncited legacy entries, invent pmids or dois, or blur external literature with governed repo artifacts",
    ):
        assert required in refs


def test_p1_v2_working_source_has_no_active_inline_citations() -> None:
    tex_files = sorted((REPO_ROOT / "papers" / "paper1" / "p1_v2").rglob("*.tex"))
    combined = "\n".join(path.read_text(encoding="utf-8") for path in tex_files)

    assert "\\cite{" not in combined
    assert "\\bibliography{" not in combined
    assert "\\bibliographystyle{" not in combined
