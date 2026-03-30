from __future__ import annotations

from dataclasses import dataclass, asdict
import json
from pathlib import Path
from typing import Any

from myopia_twin.governance.release_gates import load_release_gate_registry
from myopia_twin.governance.release_posture import (
    blocker_status,
    context_of_use_entry,
    load_release_posture_status,
    remaining_p0_count,
)
from myopia_twin.paper2.bundle_contract import validate_release_bundle_directory

PASS_EXIT_CODE = 0
BLOCKED_EXIT_CODE = 2
ERROR_EXIT_CODE = 3

_REPO_ROOT = Path(__file__).resolve().parents[3]
_MAKEFILE_PATH = _REPO_ROOT / "Makefile"
_PAPER2_RELEASE_BUNDLE_MANIFEST_FILENAME = "paper2_release_bundle_manifest.json"
_BUNDLE_ARTIFACT_MANIFEST_FILENAME = "bundle_manifest.json"
_PAPER2_RELEASE_BUNDLE_CHECKSUMS_FILENAME = "paper2_release_bundle_checksums_sha256.txt"
_ALLOWED_PAPER2_BUNDLE_STATUSES = {
    "governed_bundle_present_contract_hardened",
}


@dataclass(frozen=True)
class ReleaseGateCheckResult:
    check_id: str
    status: str
    detail: str
    evidence: tuple[str, ...] = ()

    def to_json_dict(self) -> dict[str, Any]:
        payload = asdict(self)
        payload["evidence"] = list(self.evidence)
        return payload


def _certify_v1_block(makefile_text: str) -> str:
    lines = makefile_text.splitlines()
    capture = False
    block: list[str] = []
    for line in lines:
        if line.startswith("certify-v1:"):
            capture = True
            block.append(line)
            continue
        if capture and line and not line.startswith("\t") and not line.startswith(" "):
            break
        if capture:
            block.append(line)
    return "\n".join(block)


def _result(*, check_id: str, status: str, detail: str, evidence: tuple[str, ...] = ()) -> ReleaseGateCheckResult:
    return ReleaseGateCheckResult(check_id=check_id, status=status, detail=detail, evidence=evidence)


def _paper2_bundle_check(*, bundle_dir: Path | None, require_bundle: bool) -> ReleaseGateCheckResult:
    if bundle_dir is None:
        return _result(
            check_id="paper2_bundle_contract",
            status="skipped",
            detail="paper2_bundle_dir_not_provided",
        )
    if not bundle_dir.exists():
        if require_bundle:
            return _result(
                check_id="paper2_bundle_contract",
                status="blocked",
                detail="paper2_bundle_required_but_missing",
                evidence=(str(bundle_dir),),
            )
        return _result(
            check_id="paper2_bundle_contract",
            status="skipped",
            detail="paper2_bundle_dir_missing_optional_check",
            evidence=(str(bundle_dir),),
        )
    try:
        payload = validate_release_bundle_directory(
            bundle_dir,
            manifest_filename=_PAPER2_RELEASE_BUNDLE_MANIFEST_FILENAME,
            artifact_manifest_filename=_BUNDLE_ARTIFACT_MANIFEST_FILENAME,
            checksums_filename=_PAPER2_RELEASE_BUNDLE_CHECKSUMS_FILENAME,
        )
    except Exception as exc:
        return _result(
            check_id="paper2_bundle_contract",
            status="blocked",
            detail=str(exc),
            evidence=(str(bundle_dir),),
        )
    return _result(
        check_id="paper2_bundle_contract",
        status="pass",
        detail=f"validated:{','.join(item['bundle_name'] for item in payload['bundles'])}",
        evidence=(str(bundle_dir / _PAPER2_RELEASE_BUNDLE_MANIFEST_FILENAME),),
    )


def run_local_release_gate_check(
    *,
    paper2_bundle_dir: str | Path | None = None,
    require_paper2_bundle: bool = False,
) -> dict[str, Any]:
    posture = load_release_posture_status()
    gate_registry = load_release_gate_registry()
    checks: list[ReleaseGateCheckResult] = []

    checks.append(
        _result(
            check_id="release_posture_no_remaining_p0",
            status="pass" if remaining_p0_count() == 0 else "blocked",
            detail=f"remaining_p0_count={remaining_p0_count()}",
            evidence=("data/contracts/release_posture_status_v1.json",),
        )
    )
    checks.append(
        _result(
            check_id="release_gates_active",
            status="pass" if posture["release_gates_status"] == "active" else "blocked",
            detail=f"release_gates_status={posture['release_gates_status']}",
            evidence=("data/contracts/release_posture_status_v1.json", "data/contracts/release_gate_registry_v1.json"),
        )
    )
    checks.append(
        _result(
            check_id="paper2_bundle_status_hardened",
            status="pass" if posture["paper2_release_bundle_status"] in _ALLOWED_PAPER2_BUNDLE_STATUSES else "blocked",
            detail=f"paper2_release_bundle_status={posture['paper2_release_bundle_status']}",
            evidence=("data/contracts/release_posture_status_v1.json",),
        )
    )
    cds_context = context_of_use_entry("COU_CLINICAL_DECISION_SUPPORT")
    checks.append(
        _result(
            check_id="clinical_decision_support_blocked",
            status="pass" if cds_context["status"] == "blocked" else "blocked",
            detail=f"COU_CLINICAL_DECISION_SUPPORT={cds_context['status']}",
            evidence=("data/contracts/context_of_use_registry_v1.json",),
        )
    )
    checks.append(
        _result(
            check_id="legacy_flat_fallback_release_blocked",
            status="pass" if gate_registry["paper2_artifact_release"]["legacy_flat_fallback_release_eligible"] is False else "blocked",
            detail=f"legacy_flat_fallback_release_eligible={gate_registry['paper2_artifact_release']['legacy_flat_fallback_release_eligible']}",
            evidence=("data/contracts/release_gate_registry_v1.json",),
        )
    )
    b02 = blocker_status("B02")
    checks.append(
        _result(
            check_id="legacy_release_blocker_not_p0",
            status="pass" if b02["current_severity"] != "P0" else "blocked",
            detail=f"B02.current_severity={b02['current_severity']}",
            evidence=("data/contracts/release_posture_status_v1.json",),
        )
    )
    certify_block = _certify_v1_block(_MAKEFILE_PATH.read_text(encoding="utf-8"))
    checks.append(
        _result(
            check_id="certify_v1_excludes_test_legacy",
            status="pass" if "test-legacy" not in certify_block else "blocked",
            detail="certify-v1 target excludes legacy test invocation" if "test-legacy" not in certify_block else "certify-v1 target still invokes test-legacy",
            evidence=("Makefile",),
        )
    )
    checks.append(
        _paper2_bundle_check(
            bundle_dir=None if paper2_bundle_dir is None else Path(paper2_bundle_dir),
            require_bundle=require_paper2_bundle,
        )
    )

    blocked_count = sum(1 for item in checks if item.status == "blocked")
    error_count = sum(1 for item in checks if item.status == "error")
    skipped_count = sum(1 for item in checks if item.status == "skipped")
    pass_count = sum(1 for item in checks if item.status == "pass")

    final_status = "error" if error_count else "blocked" if blocked_count else "pass"
    return {
        "contract_version": "release-gate-runner-v1",
        "final_status": final_status,
        "exit_code": exit_code_for_release_gate_status(final_status),
        "release_scope": posture["release_scope"],
        "release_posture_contract_version": posture["contract_version"],
        "release_gate_registry_version": gate_registry["contract_version"],
        "paper2_bundle_dir": None if paper2_bundle_dir is None else str(Path(paper2_bundle_dir)),
        "require_paper2_bundle": require_paper2_bundle,
        "summary": {
            "pass_count": pass_count,
            "blocked_count": blocked_count,
            "error_count": error_count,
            "skipped_count": skipped_count,
        },
        "checks": [item.to_json_dict() for item in checks],
    }


def render_release_gate_human_summary(result: dict[str, Any]) -> str:
    summary = result["summary"]
    lines = [
        f"release_gate_runner_status={result['final_status']}",
        f"pass={summary['pass_count']} blocked={summary['blocked_count']} error={summary['error_count']} skipped={summary['skipped_count']}",
    ]
    for item in result["checks"]:
        if item["status"] != "pass":
            lines.append(f"{item['status']}: {item['check_id']} -> {item['detail']}")
    return "\n".join(lines)


def exit_code_for_release_gate_status(status: str) -> int:
    if status == "pass":
        return PASS_EXIT_CODE
    if status == "blocked":
        return BLOCKED_EXIT_CODE
    return ERROR_EXIT_CODE
