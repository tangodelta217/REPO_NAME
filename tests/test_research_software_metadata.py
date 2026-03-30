from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys
import tomllib

import myopia_twin


REPO_ROOT = Path(__file__).resolve().parents[1]


def test_research_metadata_files_exist_and_versions_match_repo_package() -> None:
    pyproject = tomllib.loads((REPO_ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    codemeta = json.loads((REPO_ROOT / "codemeta.json").read_text(encoding="utf-8"))
    citation_text = (REPO_ROOT / "CITATION.cff").read_text(encoding="utf-8")

    assert pyproject["project"]["name"] == "myopia-digital-twin"
    assert pyproject["project"]["version"] == myopia_twin.__version__
    assert codemeta["name"] == "Myopia Digital Twin"
    assert codemeta["version"] == myopia_twin.__version__
    assert 'title: "Myopia Digital Twin"' in citation_text
    assert f'version: "{myopia_twin.__version__}"' in citation_text


def test_research_metadata_keeps_unresolved_repository_doi_and_license_honest() -> None:
    codemeta = json.loads((REPO_ROOT / "codemeta.json").read_text(encoding="utf-8"))
    citation_text = (REPO_ROOT / "CITATION.cff").read_text(encoding="utf-8")
    license_text = (REPO_ROOT / "LICENSE").read_text(encoding="utf-8")
    metadata_doc = (
        REPO_ROOT / "docs" / "implementation" / "RESEARCH_SOFTWARE_METADATA_PACK_v1.md"
    ).read_text(encoding="utf-8")

    assert codemeta["codeRepository"] == "HUMAN_INPUT_REQUIRED_REPOSITORY_URL"
    assert codemeta["license"] == "https://spdx.org/licenses/MIT.html"
    assert "doi" not in {key.lower() for key in codemeta}
    assert 'repository-code: "HUMAN_INPUT_REQUIRED_REPOSITORY_URL"' in citation_text
    assert 'license: "MIT"' in citation_text
    assert "doi:" not in citation_text.lower()
    assert "MIT License" in license_text
    assert "explicit `MIT` software license" in metadata_doc
    assert "No DOI, accession, or archival identifier is frozen in the repo." in metadata_doc


def test_research_metadata_authors_and_context_are_repo_verifiable() -> None:
    codemeta = json.loads((REPO_ROOT / "codemeta.json").read_text(encoding="utf-8"))
    metadata_doc = (
        REPO_ROOT / "docs" / "implementation" / "RESEARCH_SOFTWARE_METADATA_PACK_v1.md"
    ).read_text(encoding="utf-8")

    author_names = [
        (entry["givenName"], entry["familyName"])
        for entry in codemeta["author"]
    ]
    assert author_names == [("Carolina", "Picotti"), ("Mariano", "Millañanco")]
    assert "preprints/arxiv_p1/P1_ARXIV_MAIN.md" in metadata_doc
    assert "docs/research/PAPER_2_RELEASE_BUNDLE_SPEC_v1.md" in metadata_doc
    assert "docs/implementation/CREDIBILITY_EVIDENCE_PACK_v1.md" in metadata_doc


def test_research_metadata_check_script_passes() -> None:
    completed = subprocess.run(
        [sys.executable, "scripts/check_research_metadata.py"],
        cwd=REPO_ROOT,
        check=False,
        capture_output=True,
        text=True,
    )
    assert completed.returncode == 0, completed.stderr or completed.stdout
