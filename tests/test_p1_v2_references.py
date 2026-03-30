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


def test_p1_v2_references_section_contains_hardened_external_bibliography() -> None:
    refs = _read("papers/paper1/p1_v2/sections/13_references.tex").lower()

    for required in (
        "this bibliography contains only the external literature explicitly cited in the live `p1_v2` source",
        "repo-internal documents remain companion materials",
        "\\begin{thebibliography}",
        "\\bibitem{wolffsohn2019imitrials}",
        "\\bibitem{wildsoet2019imiinterventions}",
        "\\bibitem{jones2025imiinstrumentation}",
        "\\bibitem{penaranda2024cycloplegia}",
        "\\bibitem{wu2009residualflattening}",
        "10.1167/iovs.18-25955",
        "10.1167/iovs.18-25958",
        "10.1167/iovs.66.9.7",
        "10.1186/s12886-024-03529-z",
        "10.1097/icl.0b013e3181bdc41f",
    ):
        assert required in refs


def test_p1_v2_working_source_uses_inline_citations_without_bibtex_dependency() -> None:
    tex_files = sorted((REPO_ROOT / "papers" / "paper1" / "p1_v2").rglob("*.tex"))
    combined = "\n".join(path.read_text(encoding="utf-8") for path in tex_files)

    assert "\\cite{" in combined
    assert "\\bibliography{" not in combined
    assert "\\bibliographystyle{" not in combined


def test_p1_v2_canonical_bibliography_spine_exists_and_matches_live_keys() -> None:
    bib = _read("papers/paper1/sources/P1_REFERENCES_MASTER.bib").lower()
    resolved = _read("papers/paper1/sources/P1_REFERENCES_RESOLVED_v1.json").lower()

    for required in (
        "@article{wolffsohn2019imitrials",
        "@article{wildsoet2019imiinterventions",
        "@article{jones2025imiinstrumentation",
        "@article{penaranda2024cycloplegia",
        "@article{wu2009residualflattening",
        "\"resolved_verified\"",
        "\"unresolved_human_check_count\": 0",
    ):
        assert required in bib or required in resolved
