from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys
import tomllib

import myopia_twin


REPO_ROOT = Path(__file__).resolve().parents[1]


def test_archive_readiness_contract_reports_honest_pre_archive_state() -> None:
    payload = json.loads(
        (REPO_ROOT / "data" / "contracts" / "archive_readiness_status_v1.json").read_text(
            encoding="utf-8"
        )
    )

    assert payload["contract_version"] == "archive-readiness-status-v1"
    assert payload["status"] == "metadata_ready_not_archivable"
    assert payload["license_status"]["present"] is True
    assert payload["license_status"]["spdx_id"] == "MIT"
    assert payload["license_status"]["blocks_archive_readiness"] is False
    assert payload["canonical_repo_url_status"]["present"] is False
    assert payload["doi_status"]["present"] is False
    assert payload["zenodo_json_status"]["created"] is False
    assert payload["zenodo_json_status"]["supported_now"] is False
    assert "missing_explicit_software_license" not in payload["real_archive_blockers"]
    assert "missing_canonical_repository_url" in payload["real_archive_blockers"]


def test_archive_readiness_tracks_version_and_metadata_consistency() -> None:
    pyproject = tomllib.loads((REPO_ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    payload = json.loads(
        (REPO_ROOT / "data" / "contracts" / "archive_readiness_status_v1.json").read_text(
            encoding="utf-8"
        )
    )
    citation_text = (REPO_ROOT / "CITATION.cff").read_text(encoding="utf-8")
    codemeta = json.loads((REPO_ROOT / "codemeta.json").read_text(encoding="utf-8"))

    assert payload["software_identity"]["public_version"] == myopia_twin.__version__
    assert payload["software_identity"]["public_version"] == pyproject["project"]["version"]
    assert payload["metadata_consistency"]["citation_cff_consistent_with_codemeta"] is True
    assert payload["metadata_consistency"]["citation_cff_consistent_with_package_version"] is True
    assert payload["metadata_consistency"]["codemeta_consistent_with_package_version"] is True
    assert f'version: "{myopia_twin.__version__}"' in citation_text
    assert 'license: "MIT"' in citation_text
    assert codemeta["version"] == myopia_twin.__version__
    assert codemeta["license"] == "https://spdx.org/licenses/MIT.html"


def test_archive_readiness_confirms_archive_packaging_surfaces_exist_without_zenodo() -> None:
    payload = json.loads(
        (REPO_ROOT / "data" / "contracts" / "archive_readiness_status_v1.json").read_text(
            encoding="utf-8"
        )
    )

    assert payload["archive_packaging_readiness"]["paper2_rocrate_profile_present"] is True
    assert payload["archive_packaging_readiness"]["paper2_surface_conformance_contract_present"] is True
    assert payload["archive_packaging_readiness"]["paper2_manifest_and_checksum_contracts_present"] is True
    assert payload["archive_packaging_readiness"]["paper2_packaging_tests_present"] is True
    assert not (REPO_ROOT / ".zenodo.json").exists()


def test_archive_readiness_check_script_passes() -> None:
    completed = subprocess.run(
        [sys.executable, "scripts/check_archive_readiness.py"],
        cwd=REPO_ROOT,
        check=False,
        capture_output=True,
        text=True,
    )
    assert completed.returncode == 0, completed.stderr or completed.stdout
