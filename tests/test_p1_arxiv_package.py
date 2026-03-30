from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys


REPO_ROOT = Path(__file__).resolve().parents[1]


def test_p1_v2_manuscript_compiles_locally() -> None:
    manuscript_root = REPO_ROOT / "papers" / "paper1" / "p1_v2"
    for _ in range(2):
        completed = subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "P1_v2_main.tex"],
            cwd=manuscript_root,
            check=False,
            capture_output=True,
            text=True,
        )
        assert completed.returncode == 0, completed.stderr or completed.stdout


def test_p1_arxiv_builder_emits_clean_source_and_ancillary_bundle(tmp_path: Path) -> None:
    completed = subprocess.run(
        [
            sys.executable,
            "scripts/build_p1_arxiv_package.py",
            "--output-dir",
            str(tmp_path),
        ],
        cwd=REPO_ROOT,
        check=False,
        capture_output=True,
        text=True,
    )

    assert completed.returncode == 0, completed.stderr or completed.stdout
    stdout_payload = json.loads(completed.stdout)
    manifest_path = Path(stdout_payload["manifest_path"])
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

    assert manifest["contract_version"] == "p1-arxiv-package-v1"
    assert manifest["package_status"] == "arxiv_ready_source_with_ancillary"
    assert manifest["compile_report"]["status"] == "success"
    assert manifest["compile_report"]["compile_pass_count"] == 2
    assert "P1_v2_main.tex" in manifest["source_inventory"]
    assert "sections/10_appendix_proofs.tex" in manifest["source_inventory"]
    assert "anc/docs/research/P1_ARTIFACT_PACK_v1.md" in manifest["resolved_ancillary_reference_paths"]
    assert "anc/data/contracts/p1_claim_crosswalk_v1.json" in manifest["resolved_ancillary_reference_paths"]
    assert "anc/release/p1_ancillary_pack" in manifest["resolved_ancillary_reference_paths"]
    assert "P1_v2_main.pdf" in manifest["cleaned_build_artifacts"]

    assert (tmp_path / "source_bundle" / "P1_v2_main.tex").exists()
    assert (tmp_path / "source_bundle" / "sections" / "11_appendix_artifacts.tex").exists()
    assert (tmp_path / "source_bundle" / "anc" / "docs" / "research" / "P1_ARTIFACT_PACK_v1.md").exists()
    assert (tmp_path / "source_bundle" / "anc" / "data" / "contracts" / "archive_readiness_status_v1.json").exists()
    assert (tmp_path / "source_bundle" / "anc" / "spec" / "MATH_MODEL_v2.md").exists()
    assert (tmp_path / "source_bundle" / "anc" / "tests" / "test_multimodal_translator_eval.py").exists()
    assert (tmp_path / "source_bundle" / "anc" / "release" / "p1_ancillary_pack" / "p1_ancillary_manifest.json").exists()

    forbidden_suffixes = {".aux", ".log", ".out", ".pdf", ".pyc"}
    for path in (tmp_path / "source_bundle").rglob("*"):
        assert path.name != "__pycache__"
        assert path.suffix not in forbidden_suffixes
        assert not path.name.endswith(".synctex.gz")


def test_p1_arxiv_package_keeps_main_text_and_ancillary_reference_paths_in_sync(tmp_path: Path) -> None:
    completed = subprocess.run(
        [
            sys.executable,
            "scripts/build_p1_arxiv_package.py",
            "--output-dir",
            str(tmp_path),
        ],
        cwd=REPO_ROOT,
        check=False,
        capture_output=True,
        text=True,
    )

    assert completed.returncode == 0, completed.stderr or completed.stdout
    manifest = json.loads((tmp_path / "p1_v2_arxiv_manifest.json").read_text(encoding="utf-8"))

    assert "docs/research/P1_PROOF_APPENDIX_v1.md" in manifest["ancillary_reference_tokens"]
    assert "release/p1_ancillary_pack/" in manifest["ancillary_reference_tokens"]
    assert "spec/MATH_MODEL_v2.md" in manifest["ancillary_reference_tokens"]
    assert "tests/test_release_posture_status.py" in manifest["ancillary_reference_tokens"]
    assert not [
        ref for ref in manifest["resolved_ancillary_reference_paths"] if ref.endswith(".pdf")
    ]
