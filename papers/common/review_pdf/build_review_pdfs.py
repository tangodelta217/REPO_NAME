from __future__ import annotations

import re
import shutil
import subprocess
import tempfile
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[3]
COMMON_REVIEW_DIR = REPO_ROOT / "papers" / "common" / "review_pdf"


@dataclass(frozen=True)
class PaperSpec:
    key: str
    title_page: Path
    abstract: Path
    master: Path
    cover_letter: Path
    captions: Path
    assembly_plan: Path
    review_dir: Path
    review_source: Path
    review_pdf: Path
    journal_target: str
    abstract_heading: str
    visual_asset_order: list[str]
    metadata_limitations: list[str]
    preview_caveats: list[str]
    audit_source_files: list[Path]


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def extract_regex(text: str, pattern: str, label: str) -> str:
    match = re.search(pattern, text, re.MULTILINE | re.DOTALL)
    if not match:
        raise RuntimeError(f"Could not extract {label}")
    return match.group(1).strip()


def extract_p1_title(text: str) -> str:
    return extract_regex(text, r"Full title:\s*`([^`]+)`", "P1 title")


def extract_p2_title(text: str) -> str:
    return extract_regex(text, r"## Full title\s+`([^`]+)`", "P2 title")


def extract_submission_ready_abstract(text: str) -> str:
    block = extract_regex(
        text,
        r"## Submission-ready abstract\s+(.*?)(?:\n- Word count:|\n## )",
        "submission-ready abstract",
    )
    return block.strip()


def extract_master_body(text: str) -> str:
    start = text.find("## Introduction")
    if start == -1:
        raise RuntimeError("Could not find manuscript body start at '## Introduction'")
    return text[start:].strip()


def parse_captions(text: str) -> dict[str, str]:
    lines = text.splitlines()
    captions: dict[str, str] = {}
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if line.startswith("### "):
            heading = line[4:].strip()
            asset = heading.split(".", 1)[0].strip()
            j = i + 1
            caption_text = ""
            while j < len(lines):
                candidate = lines[j].strip()
                if not candidate:
                    j += 1
                    continue
                if candidate.startswith("### ") or candidate.startswith("## "):
                    break
                if candidate.startswith("- Submission-ready caption:"):
                    caption_text = candidate.split(":", 1)[1].strip().strip("`")
                    break
                if not candidate.startswith("Boundary check:"):
                    caption_text = candidate
                    break
                j += 1
            captions[asset] = caption_text
        i += 1
    return captions


def build_visual_limitations(assets: list[str], caption_map: dict[str, str]) -> list[str]:
    bullets: list[str] = []
    for asset in assets:
        caption = caption_map.get(asset, "Caption or placeholder text not extracted.")
        bullets.append(
            f"`{asset}` is not staged in the current repo-visible asset set. "
            f"This preview includes no rendered visual for it. Intended caption/placeholder text: {caption}"
        )
    return bullets


def build_review_source(
    *,
    title: str,
    journal_target: str,
    build_label: str,
    abstract_md: str,
    body_md: str,
    metadata_limitations: list[str],
    visual_limitations: list[str],
    preview_caveats: list[str],
) -> str:
    parts = [
        f"# {title}",
        "",
        f"Operational journal target: `{journal_target}`",
        "",
        "Document status: `INTERNAL DRAFT`",
        "",
        "Distribution status: `NOT FOR EXTERNAL SUBMISSION`",
        "",
        f"Local preview build date: `{build_label}`",
        "",
        "## Abstract",
        "",
        abstract_md.strip(),
        "",
        body_md.strip(),
        "",
        "## Current preview limitations",
        "",
        "### Metadata still pending",
        "",
    ]
    parts.extend(f"- {item}" for item in metadata_limitations)
    parts.extend(
        [
            "",
            "### Visual assets not staged in this preview",
            "",
        ]
    )
    parts.extend(f"- {item}" for item in visual_limitations)
    parts.extend(
        [
            "",
            "### Preview caveats",
            "",
        ]
    )
    parts.extend(f"- {item}" for item in preview_caveats)
    parts.append("")
    return "\n".join(parts)


def escape_latex(text: str) -> str:
    replacements = {
        "\\": r"\textbackslash{}",
        "&": r"\&",
        "%": r"\%",
        "$": r"\$",
        "#": r"\#",
        "_": r"\_",
        "{": r"\{",
        "}": r"\}",
        "~": r"\textasciitilde{}",
        "^": r"\textasciicircum{}",
        "<": r"\textless{}",
        ">": r"\textgreater{}",
    }
    return "".join(replacements.get(char, char) for char in text)


def process_inline(text: str) -> str:
    code_tokens: list[str] = []

    def replace_code(match: re.Match[str]) -> str:
        code_tokens.append(match.group(1))
        return f"@@CODE{len(code_tokens) - 1}@@"

    text = re.sub(r"`([^`]+)`", replace_code, text)
    text = escape_latex(text)
    for idx, token in enumerate(code_tokens):
        text = text.replace(f"@@CODE{idx}@@", r"\texttt{" + escape_latex(token) + "}")
    return text


def markdown_to_latex(markdown_text: str) -> str:
    lines = markdown_text.splitlines()
    out: list[str] = []
    paragraph: list[str] = []
    list_mode: str | None = None
    in_math_block = False

    def flush_paragraph() -> None:
        nonlocal paragraph
        if paragraph:
            joined = " ".join(part.strip() for part in paragraph if part.strip())
            if joined:
                out.append(process_inline(joined))
                out.append("")
            paragraph = []

    def close_list() -> None:
        nonlocal list_mode
        if list_mode == "itemize":
            out.append(r"\end{itemize}")
            out.append("")
        elif list_mode == "enumerate":
            out.append(r"\end{enumerate}")
            out.append("")
        list_mode = None

    for raw_line in lines:
        line = raw_line.rstrip()
        stripped = line.strip()

        if in_math_block:
            out.append(line)
            if stripped == r"\]":
                out.append("")
                in_math_block = False
            continue

        if stripped == r"\[":
            flush_paragraph()
            close_list()
            out.append(r"\[")
            in_math_block = True
            continue

        heading_match = re.match(r"^(#{1,3})\s+(.*)$", stripped)
        if heading_match:
            flush_paragraph()
            close_list()
            level = len(heading_match.group(1))
            heading_text = process_inline(heading_match.group(2).strip())
            command = {
                1: r"\section*",
                2: r"\section*",
                3: r"\subsection*",
            }[level]
            out.append(f"{command}{{{heading_text}}}")
            out.append("")
            continue

        bullet_match = re.match(r"^-\s+(.*)$", stripped)
        if bullet_match:
            flush_paragraph()
            if list_mode != "itemize":
                close_list()
                out.append(r"\begin{itemize}")
                list_mode = "itemize"
            out.append(r"\item " + process_inline(bullet_match.group(1).strip()))
            continue

        number_match = re.match(r"^\d+\.\s+(.*)$", stripped)
        if number_match:
            flush_paragraph()
            if list_mode != "enumerate":
                close_list()
                out.append(r"\begin{enumerate}")
                list_mode = "enumerate"
            out.append(r"\item " + process_inline(number_match.group(1).strip()))
            continue

        if stripped == "":
            flush_paragraph()
            continue

        if list_mode is not None:
            close_list()
        paragraph.append(line)

    flush_paragraph()
    close_list()
    return "\n".join(out).strip() + "\n"


def build_tex_document(title: str, journal_target: str, build_label: str, body_latex: str) -> str:
    return rf"""
\documentclass[11pt]{{article}}
\usepackage[margin=1in]{{geometry}}
\usepackage{{amsmath}}
\usepackage{{amssymb}}
\usepackage{{hyperref}}
\usepackage{{fancyhdr}}
\pagestyle{{fancy}}
\fancyhf{{}}
\lhead{{\textsf{{INTERNAL DRAFT}}}}
\rhead{{\textsf{{NOT FOR EXTERNAL SUBMISSION}}}}
\cfoot{{\thepage}}
\setlength{{\parindent}}{{0pt}}
\setlength{{\parskip}}{{0.7em}}
\begin{{document}}
\begin{{titlepage}}
\centering
\vspace*{{2cm}}
{{\LARGE\bfseries {escape_latex(title)}\par}}
\vspace{{1.2cm}}
{{\large Operational journal target: {escape_latex(journal_target)}\par}}
\vspace{{1.0cm}}
{{\Large\bfseries INTERNAL DRAFT\par}}
\vspace{{0.3cm}}
{{\large\bfseries NOT FOR EXTERNAL SUBMISSION\par}}
\vspace{{1.2cm}}
{{\normalsize Local preview build date: {escape_latex(build_label)}\par}}
\vfill
{{\small This PDF is an internal reading preview compiled from the current manuscript and editorial support files. It is not a submission-ready package.\par}}
\end{{titlepage}}
{body_latex}
\end{{document}}
""".strip() + "\n"


def run_command(command: list[str], cwd: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        command,
        cwd=cwd,
        text=True,
        capture_output=True,
        check=False,
    )


def compile_pdf(tex_text: str, output_pdf: Path) -> tuple[bool, str]:
    if shutil.which("xelatex") is None:
        return False, "xelatex not found in PATH"

    with tempfile.TemporaryDirectory(prefix="review_pdf_build_") as temp_dir_str:
        temp_dir = Path(temp_dir_str)
        tex_path = temp_dir / "review.tex"
        tex_path.write_text(tex_text, encoding="utf-8")

        for _ in range(2):
            result = run_command(
                ["xelatex", "-interaction=nonstopmode", "-halt-on-error", tex_path.name],
                cwd=temp_dir,
            )
            if result.returncode != 0:
                return False, (result.stdout + "\n" + result.stderr).strip()

        built_pdf = temp_dir / "review.pdf"
        if not built_pdf.exists():
            return False, "xelatex reported success but review.pdf was not created"
        output_pdf.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(built_pdf, output_pdf)
        return True, "xelatex build succeeded"


def verify_pdf(path: Path) -> tuple[bool, str]:
    if not path.exists():
        return False, "PDF file does not exist"
    if path.stat().st_size == 0:
        return False, "PDF file is empty"
    if shutil.which("pdfinfo") is None:
        return False, "pdfinfo not found in PATH"
    result = run_command(["pdfinfo", path.name], cwd=path.parent)
    if result.returncode != 0:
        return False, (result.stdout + "\n" + result.stderr).strip()
    return True, result.stdout.strip()


def build_paper(spec: PaperSpec, build_label: str) -> dict[str, object]:
    title_page_text = read_text(spec.title_page)
    abstract_text = read_text(spec.abstract)
    master_text = read_text(spec.master)
    captions_text = read_text(spec.captions)

    title = extract_p1_title(title_page_text) if spec.key == "P1" else extract_p2_title(title_page_text)
    abstract_md = extract_submission_ready_abstract(abstract_text)
    body_md = extract_master_body(master_text)
    caption_map = parse_captions(captions_text)
    visual_limitations = build_visual_limitations(spec.visual_asset_order, caption_map)

    review_source_text = build_review_source(
        title=title,
        journal_target=spec.journal_target,
        build_label=build_label,
        abstract_md=abstract_md,
        body_md=body_md,
        metadata_limitations=spec.metadata_limitations,
        visual_limitations=visual_limitations,
        preview_caveats=spec.preview_caveats,
    )
    spec.review_dir.mkdir(parents=True, exist_ok=True)
    spec.review_source.write_text(review_source_text, encoding="utf-8")

    body_latex = markdown_to_latex(
        "\n\n".join(
            [
                "## Abstract",
                abstract_md.strip(),
                body_md.strip(),
                "## Current preview limitations",
                "### Metadata still pending",
                "\n".join(f"- {item}" for item in spec.metadata_limitations),
                "### Visual assets not staged in this preview",
                "\n".join(f"- {item}" for item in visual_limitations),
                "### Preview caveats",
                "\n".join(f"- {item}" for item in spec.preview_caveats),
            ]
        )
    )
    tex_text = build_tex_document(title, spec.journal_target, build_label, body_latex)
    build_ok, build_message = compile_pdf(tex_text, spec.review_pdf)
    verify_ok = False
    verify_message = "PDF not verified because build failed"
    if build_ok:
        verify_ok, verify_message = verify_pdf(spec.review_pdf)

    return {
        "key": spec.key,
        "title": title,
        "review_source": spec.review_source,
        "review_pdf": spec.review_pdf,
        "build_ok": build_ok,
        "build_message": build_message,
        "verify_ok": verify_ok,
        "verify_message": verify_message,
        "visual_limitations": visual_limitations,
        "metadata_limitations": spec.metadata_limitations,
        "preview_caveats": spec.preview_caveats,
        "source_files": spec.audit_source_files,
    }


def build_audit(results: list[dict[str, object]], build_label: str) -> str:
    lines = [
        "# Review PDF Build Audit",
        "",
        "## Scope",
        "",
        "Internal preview PDF build for `P1` and `P2`.",
        "These outputs are `INTERNAL DRAFT` and `NOT FOR EXTERNAL SUBMISSION`.",
        "",
        "## Build date",
        "",
        f"- local preview build date: `{build_label}`",
        "",
        "## Pipeline detection",
        "",
        "- ready-made Markdown->PDF pipeline in PATH: `not found`",
        "- ready-made HTML->PDF pipeline in PATH: `not found`",
        "- available local PDF engine used: `xelatex`",
        "- PDF integrity verification tool used: `pdfinfo`",
        "",
    ]

    for result in results:
        key = result["key"]
        lines.extend(
            [
                f"## {key}",
                "",
                "### Fuentes usadas",
                "",
            ]
        )
        for source_path in result["source_files"]:
            lines.append(f"- `{source_path.relative_to(REPO_ROOT)}`")

        lines.extend(
            [
                "",
                "### Pipeline usado",
                "",
                "- generated review markdown source from current manuscript and editorial support files",
                "- converted generated markdown to LaTeX with the local preview builder",
                "- compiled LaTeX to PDF with `xelatex`",
                "- verified output with `pdfinfo`",
                "",
                "### Fallback de conversión",
                "",
                "- `yes`",
                "- reason: no `pandoc`, `wkhtmltopdf`, `weasyprint`, `libreoffice`, `soffice`, or browser print-to-PDF executable was found in PATH",
                "",
                "### Archivos generados",
                "",
                f"- `{Path(result['review_source']).relative_to(REPO_ROOT)}`",
                f"- `{Path(result['review_pdf']).relative_to(REPO_ROOT)}`",
                "",
                "### Estado de build",
                "",
                f"- PDF build: `{'ok' if result['build_ok'] else 'failed'}`",
                f"- build detail: `{str(result['build_message']).strip()}`",
                f"- PDF verification: `{'ok' if result['verify_ok'] else 'failed'}`",
                f"- verification detail: `{str(result['verify_message']).strip()}`",
                "",
                "### Limitaciones del preview",
                "",
            ]
        )
        for item in result["metadata_limitations"]:
            lines.append(f"- {item}")
        for item in result["preview_caveats"]:
            lines.append(f"- {item}")

        lines.extend(
            [
                "",
                "### Assets faltantes no incluidos",
                "",
            ]
        )
        for item in result["visual_limitations"]:
            lines.append(f"- {item}")
        lines.append("")

    return "\n".join(lines)


def main() -> int:
    COMMON_REVIEW_DIR.mkdir(parents=True, exist_ok=True)
    p1_review_dir = REPO_ROOT / "papers" / "paper1" / "review_pdf"
    p2_review_dir = REPO_ROOT / "papers" / "paper2" / "review_pdf"
    p1_review_dir.mkdir(parents=True, exist_ok=True)
    p2_review_dir.mkdir(parents=True, exist_ok=True)

    build_label = datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S %Z")

    specs = [
        PaperSpec(
            key="P1",
            title_page=REPO_ROOT / "papers" / "paper1" / "manuscript" / "P1_TITLE_PAGE.md",
            abstract=REPO_ROOT / "papers" / "paper1" / "manuscript" / "P1_ABSTRACT.md",
            master=REPO_ROOT / "papers" / "paper1" / "manuscript" / "P1_MASTER.md",
            cover_letter=REPO_ROOT / "papers" / "paper1" / "manuscript" / "P1_COVER_LETTER.md",
            captions=REPO_ROOT / "papers" / "paper1" / "figures" / "P1_CAPTIONS.md",
            assembly_plan=REPO_ROOT / "papers" / "paper1" / "figures" / "P1_SUBMISSION_ASSEMBLY_PLAN.md",
            review_dir=p1_review_dir,
            review_source=p1_review_dir / "P1_review_source.md",
            review_pdf=p1_review_dir / "P1_review_draft.pdf",
            journal_target="Vision Research",
            abstract_heading="Abstract",
            visual_asset_order=[
                "Fig 1",
                "Fig 2",
                "Fig 3",
                "Fig 4",
                "Table 1",
                "Table 2",
                "Table 3",
                "Table 4",
            ],
            metadata_limitations=[
                "Author list, affiliations, and corresponding-author details remain pending human confirmation and are intentionally omitted from this preview.",
                "Funding, conflict-of-interest, acknowledgements, prior-posting status, and final AI-use yes/no confirmation remain pending human confirmation.",
                "Repository URL, release tag, and final data/code access posture remain unresolved and are intentionally not invented in this preview.",
            ],
            preview_caveats=[
                "This preview omits the full cover letter and full submission declarations to preserve reading flow.",
                "No authoritative staging path or final staged visual assets are visible in the current repo state; visuals therefore appear only as pending-asset notes in the final section.",
                "The PDF is for internal reading only. It is not a submission-ready package and does not change the foundational, theoretical, non-validation boundary of Paper 1.",
            ],
            audit_source_files=[
                REPO_ROOT / "papers" / "paper1" / "manuscript" / "P1_MASTER.md",
                REPO_ROOT / "papers" / "paper1" / "manuscript" / "P1_ABSTRACT.md",
                REPO_ROOT / "papers" / "paper1" / "manuscript" / "P1_TITLE_PAGE.md",
                REPO_ROOT / "papers" / "paper1" / "manuscript" / "P1_COVER_LETTER.md",
                REPO_ROOT / "papers" / "paper1" / "figures" / "P1_CAPTIONS.md",
                REPO_ROOT / "papers" / "paper1" / "figures" / "P1_SUBMISSION_ASSEMBLY_PLAN.md",
                REPO_ROOT / "papers" / "common" / "FINAL_LOCAL_SUBMISSION_FREEZE.md",
                REPO_ROOT / "papers" / "common" / "FINAL_ASSET_STAGING_AUDIT.md",
                REPO_ROOT / "papers" / "common" / "JOURNAL_TARGET_MATRIX.md",
            ],
        ),
        PaperSpec(
            key="P2",
            title_page=REPO_ROOT / "papers" / "paper2" / "manuscript" / "P2_TITLE_PAGE.md",
            abstract=REPO_ROOT / "papers" / "paper2" / "manuscript" / "P2_ABSTRACT.md",
            master=REPO_ROOT / "papers" / "paper2" / "manuscript" / "P2_MASTER.md",
            cover_letter=REPO_ROOT / "papers" / "paper2" / "manuscript" / "P2_COVER_LETTER.md",
            captions=REPO_ROOT / "papers" / "paper2" / "figures" / "P2_CAPTIONS.md",
            assembly_plan=REPO_ROOT / "papers" / "paper2" / "figures" / "P2_SUBMISSION_ASSEMBLY_PLAN.md",
            review_dir=p2_review_dir,
            review_source=p2_review_dir / "P2_review_source.md",
            review_pdf=p2_review_dir / "P2_review_draft.pdf",
            journal_target="BMJ Open Ophthalmology",
            abstract_heading="Abstract",
            visual_asset_order=[
                "Figure 2",
                "Figure 3",
                "Figure 4",
                "Figure 5",
                "Table 4",
            ],
            metadata_limitations=[
                "Final BMJ article-type label, author list, affiliations, corresponding-author details, funding, and conflict-of-interest statements remain pending human confirmation.",
                "Institutionally accurate ethics, waiver, consent, and governance wording remain pending human confirmation and are intentionally not invented in this preview.",
                "Repository or archive details, release identifier, final data/code access pathway, AI-use confirmation, prior-posting status, and acknowledgements remain unresolved and are intentionally not invented in this preview.",
            ],
            preview_caveats=[
                "This preview omits the full cover letter and full submission declarations to preserve reading flow.",
                "No authoritative staging path or final staged visual assets are visible in the current repo state; visuals therefore appear only as pending-asset notes in the final section.",
                "The current BMJ main-text `5-item` lock still requires human confirmation. This preview follows the recommended set in the current assembly plan and preserves the empirical, research-only, non-causal boundary of Paper 2.",
            ],
            audit_source_files=[
                REPO_ROOT / "papers" / "paper2" / "manuscript" / "P2_MASTER.md",
                REPO_ROOT / "papers" / "paper2" / "manuscript" / "P2_ABSTRACT.md",
                REPO_ROOT / "papers" / "paper2" / "manuscript" / "P2_TITLE_PAGE.md",
                REPO_ROOT / "papers" / "paper2" / "manuscript" / "P2_COVER_LETTER.md",
                REPO_ROOT / "papers" / "paper2" / "figures" / "P2_CAPTIONS.md",
                REPO_ROOT / "papers" / "paper2" / "figures" / "P2_SUBMISSION_ASSEMBLY_PLAN.md",
                REPO_ROOT / "papers" / "common" / "FINAL_LOCAL_SUBMISSION_FREEZE.md",
                REPO_ROOT / "papers" / "common" / "FINAL_ASSET_STAGING_AUDIT.md",
                REPO_ROOT / "papers" / "common" / "JOURNAL_TARGET_MATRIX.md",
            ],
        ),
    ]

    results = [build_paper(spec, build_label) for spec in specs]
    audit_text = build_audit(results, build_label)
    (COMMON_REVIEW_DIR / "REVIEW_PDF_BUILD_AUDIT.md").write_text(audit_text, encoding="utf-8")

    failures = [result for result in results if not (result["build_ok"] and result["verify_ok"])]
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
