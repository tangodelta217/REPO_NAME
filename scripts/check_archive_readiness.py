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
ARCHIVE_STATUS_PATH = REPO_ROOT / "data" / "contracts" / "archive_readiness_status_v1.json"
ARCHIVE_DOC_PATH = REPO_ROOT / "docs" / "implementation" / "ARCHIVE_AND_DOI_READINESS_v1.md"
PLAYBOOK_PATH = REPO_ROOT / "docs" / "implementation" / "DOI_RELEASE_PLAYBOOK_v1.md"
ROCRATE_PROFILE_PATH = REPO_ROOT / "docs" / "implementation" / "PAPER2_ROCRATE_PROFILE_v1.md"
SURFACE_CONFORMANCE_CONTRACT_PATH = (
    REPO_ROOT / "data" / "contracts" / "paper2_release_surface_conformance_v1.json"
)
PAPER2_BUNDLE_SCHEMA_PATH = REPO_ROOT / "data" / "schemas" / "paper2_bundle_manifest.schema.json"
PAPER2_RELEASE_BUNDLE_SCHEMA_PATH = (
    REPO_ROOT / "data" / "schemas" / "paper2_release_bundle.schema.json"
)
ZENODO_PATH = REPO_ROOT / ".zenodo.json"
REPOSITORY_PLACEHOLDER = "HUMAN_INPUT_REQUIRED_REPOSITORY_URL"


def _read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _package_version_from_init() -> str:
    text = _read_text(PACKAGE_INIT_PATH)
    match = re.search(r'^__version__ = "([^"]+)"$', text, flags=re.MULTILINE)
    if not match:
        raise AssertionError("src/myopia_twin/__init__.py is missing __version__")
    return match.group(1)


def _has_explicit_license() -> bool:
    return any(path.is_file() for path in REPO_ROOT.glob("LICENSE*"))


def main() -> int:
    pyproject = tomllib.loads(_read_text(PYPROJECT_PATH))
    citation_text = _read_text(CITATION_PATH)
    codemeta = json.loads(_read_text(CODEMETA_PATH))
    archive_status = json.loads(_read_text(ARCHIVE_STATUS_PATH))
    archive_doc = _read_text(ARCHIVE_DOC_PATH)
    playbook = _read_text(PLAYBOOK_PATH)
    rocrate_profile = _read_text(ROCRATE_PROFILE_PATH)
    conformance_contract = json.loads(_read_text(SURFACE_CONFORMANCE_CONTRACT_PATH))
    package_version = _package_version_from_init()

    if archive_status["contract_version"] != "archive-readiness-status-v1":
        raise AssertionError("archive readiness contract version drift")
    if archive_status["status"] != "metadata_ready_not_archivable":
        raise AssertionError("archive readiness status drift")

    if pyproject["project"]["version"] != package_version:
        raise AssertionError("package version drift")
    if archive_status["software_identity"]["public_version"] != package_version:
        raise AssertionError("archive status version drift")
    if archive_status["software_identity"]["version_consistent"] is not True:
        raise AssertionError("archive status must record version consistency")

    if 'repository-code: "HUMAN_INPUT_REQUIRED_REPOSITORY_URL"' not in citation_text:
        raise AssertionError("CITATION.cff repository placeholder drift")
    if codemeta["codeRepository"] != REPOSITORY_PLACEHOLDER:
        raise AssertionError("codemeta repository placeholder drift")

    license_present = _has_explicit_license()
    if not license_present:
        raise AssertionError("archive readiness script expects an explicit license file")
    if archive_status["license_status"]["present"] is not True:
        raise AssertionError("archive status license presence drift")
    if archive_status["license_status"]["spdx_id"] != "MIT":
        raise AssertionError("archive status license SPDX drift")
    if archive_status["license_status"]["blocks_archive_readiness"] is not False:
        raise AssertionError("archive status license blocker drift")
    if archive_status["canonical_repo_url_status"]["present"] is not False:
        raise AssertionError("archive status repository URL presence drift")
    if archive_status["zenodo_json_status"]["supported_now"] is not False:
        raise AssertionError("archive status must keep .zenodo unsupported")
    if ZENODO_PATH.exists():
        raise AssertionError(".zenodo.json must not exist while required fields are unresolved")

    if "paper2_release_surface_conformance_v1.json" not in rocrate_profile:
        raise AssertionError("RO-Crate profile drift")
    if conformance_contract["contract_version"] != "paper2-release-surface-conformance-v1":
        raise AssertionError("surface conformance contract drift")
    if not PAPER2_BUNDLE_SCHEMA_PATH.exists() or not PAPER2_RELEASE_BUNDLE_SCHEMA_PATH.exists():
        raise AssertionError("Paper 2 schema surface missing")

    semantic_doc_checks = {
        "metadata_ready_not_archivable": ["metadata_ready_not_archivable"],
        "mit_license": ["mit", "explicit software license"],
        "canonical_repository_url": ["canonical repository url"],
        "zenodo_creation_guard": ["do not create `.zenodo.json`"],
    }
    joined_docs = f"{archive_doc}\n{playbook}".lower()
    for check_name, acceptable_fragments in semantic_doc_checks.items():
        if not any(fragment in joined_docs for fragment in acceptable_fragments):
            raise AssertionError(f"archive docs missing required semantic check: {check_name}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
