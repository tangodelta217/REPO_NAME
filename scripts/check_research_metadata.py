from __future__ import annotations

import json
from pathlib import Path
import re
import sys
import tomllib


REPO_ROOT = Path(__file__).resolve().parents[1]
PYPROJECT_PATH = REPO_ROOT / "pyproject.toml"
PACKAGE_INIT_PATH = REPO_ROOT / "src" / "myopia_twin" / "__init__.py"
CITATION_PATH = REPO_ROOT / "CITATION.cff"
CODEMETA_PATH = REPO_ROOT / "codemeta.json"
METADATA_DOC_PATH = (
    REPO_ROOT / "docs" / "implementation" / "RESEARCH_SOFTWARE_METADATA_PACK_v1.md"
)

REPOSITORY_PLACEHOLDER = "HUMAN_INPUT_REQUIRED_REPOSITORY_URL"
EXPECTED_SOFTWARE_NAME = "Myopia Digital Twin"


def _read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _package_version_from_init() -> str:
    text = _read_text(PACKAGE_INIT_PATH)
    match = re.search(r'^__version__ = "([^"]+)"$', text, flags=re.MULTILINE)
    if not match:
        raise AssertionError("src/myopia_twin/__init__.py is missing __version__")
    return match.group(1)


def main() -> int:
    pyproject = tomllib.loads(_read_text(PYPROJECT_PATH))
    pyproject_version = str(pyproject["project"]["version"])
    pyproject_name = str(pyproject["project"]["name"])
    package_version = _package_version_from_init()
    citation_text = _read_text(CITATION_PATH)
    codemeta = json.loads(_read_text(CODEMETA_PATH))
    metadata_doc = _read_text(METADATA_DOC_PATH)

    expected_citation_lines = [
        'title: "Myopia Digital Twin"',
        'version: "0.1.0"',
        'type: "software"',
        'license: "MIT"',
        'repository-code: "HUMAN_INPUT_REQUIRED_REPOSITORY_URL"',
        'family-names: "Picotti"',
        'family-names: "Millañanco"',
    ]
    for line in expected_citation_lines:
        if line not in citation_text:
            raise AssertionError(f"CITATION.cff missing expected line: {line}")

    if "doi:" in citation_text.lower():
        raise AssertionError("CITATION.cff must not invent a DOI")
    license_text = _read_text(REPO_ROOT / "LICENSE")
    if "MIT License" not in license_text:
        raise AssertionError("LICENSE must contain the MIT License text")

    if pyproject_name != "myopia-digital-twin":
        raise AssertionError("pyproject package name drift")
    if pyproject_version != package_version:
        raise AssertionError("pyproject version and package __version__ drift")
    if codemeta["name"] != EXPECTED_SOFTWARE_NAME:
        raise AssertionError("codemeta name drift")
    if codemeta["version"] != pyproject_version:
        raise AssertionError("codemeta version drift")
    if codemeta["codeRepository"] != REPOSITORY_PLACEHOLDER:
        raise AssertionError("codemeta repository placeholder drift")
    if codemeta.get("license") != "https://spdx.org/licenses/MIT.html":
        raise AssertionError("codemeta license drift")
    if any(key.lower() == "doi" for key in codemeta):
        raise AssertionError("codemeta must not invent a DOI")

    author_names = [
        (item["givenName"], item["familyName"])
        for item in codemeta["author"]
    ]
    if author_names != [("Carolina", "Picotti"), ("Mariano", "Millañanco")]:
        raise AssertionError("codemeta author list drift")

    required_doc_fragments = [
        "explicit `MIT` software license",
        "HUMAN_INPUT_REQUIRED_REPOSITORY_URL",
        "No DOI, accession, or archival identifier is frozen in the repo.",
    ]
    for fragment in required_doc_fragments:
        if fragment not in metadata_doc:
            raise AssertionError(f"metadata doc missing required fragment: {fragment}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
