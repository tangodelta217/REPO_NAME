from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import shutil
import subprocess
from typing import Any


REPO_ROOT = Path(__file__).resolve().parents[1]
MANUSCRIPT_ROOT = REPO_ROOT / "papers" / "paper1" / "p1_v2"
MAIN_TEX = MANUSCRIPT_ROOT / "P1_v2_main.tex"
DEFAULT_OUTPUT_DIR = REPO_ROOT / "release" / "p1_v2_arxiv"
SOURCE_BUNDLE_DIRNAME = "source_bundle"
MANIFEST_FILENAME = "p1_v2_arxiv_manifest.json"
BUILD_ARTIFACT_NAMES = {
    "P1_v2_main.aux",
    "P1_v2_main.log",
    "P1_v2_main.out",
    "P1_v2_main.pdf",
    "P1_v2_main.fls",
    "P1_v2_main.fdb_latexmk",
    "P1_v2_main.synctex.gz",
}
PATH_PREFIXES = ("docs/", "data/", "release/", "spec/", "tests/", "papers/", "scripts/")
ROOT_LEVEL_REFERENCES = {"CITATION.cff", "codemeta.json"}
EXTRA_ANCILLARY_REFERENCES = {
    Path("docs/implementation/COUNTERFACTUAL_OUTPUT_POLICY_v1.md"),
}


def _utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _iter_input_targets(tex_path: Path) -> list[Path]:
    text = _read_text(tex_path)
    targets: list[Path] = []
    for match in re.finditer(r"\\input\{([^}]+)\}", text):
        raw = match.group(1)
        candidate = Path(raw)
        if candidate.suffix != ".tex":
            candidate = candidate.with_suffix(".tex")
        targets.append((tex_path.parent / candidate).resolve())
    return targets


def _iter_graphics_targets(tex_path: Path) -> list[Path]:
    text = _read_text(tex_path)
    targets: list[Path] = []
    for match in re.finditer(r"\\includegraphics(?:\[[^]]*\])?\{([^}]+)\}", text):
        raw = match.group(1)
        candidate = tex_path.parent / raw
        if candidate.suffix:
            resolved = candidate.resolve()
            if resolved.exists():
                targets.append(resolved)
            continue
        for suffix in (".pdf", ".png", ".jpg", ".jpeg"):
            resolved = candidate.with_suffix(suffix).resolve()
            if resolved.exists():
                targets.append(resolved)
                break
    return targets


def collect_source_files() -> list[Path]:
    seen: set[Path] = set()
    ordered: list[Path] = []
    stack = [MAIN_TEX.resolve()]
    while stack:
        current = stack.pop()
        if current in seen:
            continue
        seen.add(current)
        if not current.exists():
            raise FileNotFoundError(f"p1_arxiv_missing_source:{current.relative_to(REPO_ROOT)}")
        ordered.append(current)
        for target in reversed(_iter_input_targets(current)):
            stack.append(target)
    graphics: list[Path] = []
    for tex_path in ordered:
        graphics.extend(_iter_graphics_targets(tex_path))
    for graphic in graphics:
        if graphic not in seen:
            seen.add(graphic)
            ordered.append(graphic)
    return sorted(ordered, key=lambda path: str(path.relative_to(REPO_ROOT)))


def _looks_like_repo_reference(token: str) -> bool:
    return token in ROOT_LEVEL_REFERENCES or token.startswith(PATH_PREFIXES)


def collect_ancillary_references(source_files: list[Path]) -> list[str]:
    references: set[str] = set()
    pattern = re.compile(r"\\texttt\{([^}]+)\}")
    for path in source_files:
        if path.suffix != ".tex":
            continue
        for match in pattern.finditer(_read_text(path)):
            token = match.group(1).strip()
            if _looks_like_repo_reference(token):
                references.add(token)
    for extra in EXTRA_ANCILLARY_REFERENCES:
        references.add(str(extra))
    return sorted(references)


def _copy_path(relative_path: Path, destination_root: Path) -> list[str]:
    source_path = REPO_ROOT / relative_path
    if not source_path.exists():
        raise FileNotFoundError(f"p1_arxiv_missing_ancillary:{relative_path}")
    destination = destination_root / relative_path
    destination.parent.mkdir(parents=True, exist_ok=True)
    if source_path.is_dir():
        if destination.exists():
            shutil.rmtree(destination)
        shutil.copytree(source_path, destination)
        copied: list[str] = []
        for path in sorted(destination.rglob("*")):
            if path.is_file():
                copied.append(str(path.relative_to(destination_root)))
        return copied
    shutil.copy2(source_path, destination)
    return [str(destination.relative_to(destination_root))]


def copy_source_bundle(source_files: list[Path], source_bundle_dir: Path) -> list[str]:
    copied: list[str] = []
    for source_path in source_files:
        relative_path = source_path.relative_to(MANUSCRIPT_ROOT)
        destination = source_bundle_dir / relative_path
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source_path, destination)
        copied.append(str(destination.relative_to(source_bundle_dir)))
    return sorted(copied)


def copy_ancillary_bundle(reference_tokens: list[str], ancillary_dir: Path) -> list[str]:
    copied: set[str] = set()
    for token in reference_tokens:
        normalized = token.rstrip("/")
        copied.update(_copy_path(Path(normalized), ancillary_dir))
    return sorted(copied)


def compile_source_bundle(source_bundle_dir: Path, compiler: str) -> dict[str, Any]:
    commands = [[compiler, "-interaction=nonstopmode", "-halt-on-error", "P1_v2_main.tex"] for _ in range(2)]
    runs: list[dict[str, Any]] = []
    for command in commands:
        completed = subprocess.run(
            command,
            cwd=source_bundle_dir,
            check=False,
            capture_output=True,
            text=True,
        )
        runs.append(
            {
                "command": command,
                "returncode": completed.returncode,
                "stdout_tail": completed.stdout[-1000:],
                "stderr_tail": completed.stderr[-1000:],
            }
        )
        if completed.returncode != 0:
            raise RuntimeError(
                "p1_arxiv_compile_failed:"
                + json.dumps(runs[-1], ensure_ascii=False)
            )
    return {
        "compiler": compiler,
        "compile_pass_count": len(runs),
        "runs": runs,
        "status": "success",
    }


def cleanup_build_artifacts(source_bundle_dir: Path) -> list[str]:
    removed: list[str] = []
    for name in sorted(BUILD_ARTIFACT_NAMES):
        path = source_bundle_dir / name
        if path.exists():
            path.unlink()
            removed.append(name)
    return removed


def _collect_forbidden_paths(root: Path) -> list[str]:
    forbidden: list[str] = []
    for path in root.rglob("*"):
        if path.name in {"__pycache__", ".DS_Store"}:
            forbidden.append(str(path.relative_to(root)))
            continue
        if path.is_file() and (
            path.suffix in {".aux", ".log", ".out", ".pdf", ".pyc"}
            or path.name.endswith(".synctex.gz")
            or path.name in {"P1_v2_main.fls", "P1_v2_main.fdb_latexmk"}
        ):
            forbidden.append(str(path.relative_to(root)))
    return sorted(forbidden)


def build_p1_arxiv_package(
    output_dir: str | Path = DEFAULT_OUTPUT_DIR,
    compiler: str = "pdflatex",
) -> Path:
    target_dir = Path(output_dir)
    if target_dir.exists():
        shutil.rmtree(target_dir)
    source_bundle_dir = target_dir / SOURCE_BUNDLE_DIRNAME
    ancillary_dir = source_bundle_dir / "anc"
    ancillary_dir.mkdir(parents=True, exist_ok=True)

    source_files = collect_source_files()
    source_inventory = copy_source_bundle(source_files, source_bundle_dir)
    ancillary_references = collect_ancillary_references(source_files)
    ancillary_inventory = copy_ancillary_bundle(ancillary_references, ancillary_dir)
    compile_report = compile_source_bundle(source_bundle_dir, compiler)
    cleaned_artifacts = cleanup_build_artifacts(source_bundle_dir)
    forbidden_paths = _collect_forbidden_paths(source_bundle_dir)
    if forbidden_paths:
        raise RuntimeError(f"p1_arxiv_forbidden_files_present:{forbidden_paths}")

    resolved_reference_paths: list[str] = []
    for token in ancillary_references:
        normalized = token.rstrip("/")
        destination = ancillary_dir / normalized
        if not destination.exists():
            raise FileNotFoundError(f"p1_arxiv_missing_packaged_reference:{normalized}")
        resolved_reference_paths.append(str(Path("anc") / normalized))

    manifest = {
        "contract_version": "p1-arxiv-package-v1",
        "built_at": _utc_now(),
        "package_root": str(target_dir.relative_to(REPO_ROOT)) if target_dir.is_relative_to(REPO_ROOT) else str(target_dir),
        "source_bundle": SOURCE_BUNDLE_DIRNAME,
        "main_tex": f"{SOURCE_BUNDLE_DIRNAME}/P1_v2_main.tex",
        "ancillary_root": f"{SOURCE_BUNDLE_DIRNAME}/anc",
        "compile_report": compile_report,
        "source_inventory": source_inventory,
        "ancillary_inventory": ancillary_inventory,
        "ancillary_reference_tokens": ancillary_references,
        "resolved_ancillary_reference_paths": resolved_reference_paths,
        "cleaned_build_artifacts": cleaned_artifacts,
        "forbidden_patterns_checked": [
            "*.aux",
            "*.log",
            "*.out",
            "*.pdf",
            "*.pyc",
            "*.synctex.gz",
            "__pycache__",
        ],
        "package_status": "arxiv_ready_source_with_ancillary",
    }
    manifest_path = target_dir / MANIFEST_FILENAME
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return manifest_path


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build the reproducible arXiv-ready P1_v2 source and ancillary package."
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=DEFAULT_OUTPUT_DIR,
        help="Directory where the arXiv-ready package will be written.",
    )
    parser.add_argument(
        "--compiler",
        default="pdflatex",
        help="LaTeX compiler used for the local compile check.",
    )
    args = parser.parse_args()

    manifest_path = build_p1_arxiv_package(args.output_dir, compiler=args.compiler)
    print(
        json.dumps(
            {
                "manifest_path": str(manifest_path),
                "output_dir": str(args.output_dir),
                "package_status": "arxiv_ready_source_with_ancillary",
            },
            ensure_ascii=False,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
