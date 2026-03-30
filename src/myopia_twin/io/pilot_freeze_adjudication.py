from __future__ import annotations

from dataclasses import dataclass
import json
from pathlib import Path
from typing import Any, Literal

from myopia_twin.io.pilot_site_opening_audit import (
    PilotSiteOpeningAuditReport,
    audit_pilot_site_opening_payload,
    load_pilot_site_opening_mock_audit_request,
)
from myopia_twin.io.pilot_site_packet import validate_pilot_site_packet_payload
from myopia_twin.io.qc_rules import evaluate_pilot_visit_qc

FreezeStatus = Literal["no_freeze", "freeze_candidate", "adjudicated_mock_freeze", "blocked"]
CriterionOutcome = Literal["pass", "partial", "blocked"]
SuitabilityStatus = Literal["not_applicable", "blocked", "candidate_only", "mock_adjudicated_only"]

_REPO_ROOT = Path(__file__).resolve().parents[3]
PILOT_FREEZE_ADJUDICATION_PATH = _REPO_ROOT / "data" / "contracts" / "pilot_freeze_adjudication_v1.json"


@dataclass(frozen=True)
class PilotFreezeCriterionResult:
    criterion_id: str
    outcome: CriterionOutcome
    detail: str
    reason_codes: tuple[str, ...]

    def to_json_dict(self) -> dict[str, object]:
        return {
            "criterion_id": self.criterion_id,
            "outcome": self.outcome,
            "detail": self.detail,
            "reason_codes": list(self.reason_codes),
        }


@dataclass(frozen=True)
class PilotFreezeAdjudicationReport:
    adjudication_contract_version: str
    freeze_id: str
    site_id: str
    study_subject_id: str | None
    status: FreezeStatus
    criteria: tuple[PilotFreezeCriterionResult, ...]
    blocking_criteria: tuple[str, ...]
    partial_criteria: tuple[str, ...]
    suitability: dict[str, SuitabilityStatus]
    site_opening_report: dict[str, object]

    def to_json_dict(self) -> dict[str, object]:
        return {
            "adjudication_contract_version": self.adjudication_contract_version,
            "freeze_id": self.freeze_id,
            "site_id": self.site_id,
            "study_subject_id": self.study_subject_id,
            "status": self.status,
            "criteria": [item.to_json_dict() for item in self.criteria],
            "blocking_criteria": list(self.blocking_criteria),
            "partial_criteria": list(self.partial_criteria),
            "suitability": dict(self.suitability),
            "site_opening_report": self.site_opening_report,
        }


def _load_json(path: str | Path) -> dict[str, Any]:
    payload = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError(f"json_payload_invalid:not_object:{path}")
    return payload


def _resolve_path(base_path: Path, relative_or_absolute: str) -> Path:
    candidate = Path(relative_or_absolute)
    if candidate.is_absolute():
        return candidate
    return (base_path / candidate).resolve()


def _criterion(
    criterion_id: str,
    outcome: CriterionOutcome,
    detail: str,
    *reason_codes: str,
) -> PilotFreezeCriterionResult:
    return PilotFreezeCriterionResult(
        criterion_id=criterion_id,
        outcome=outcome,
        detail=detail,
        reason_codes=tuple(reason_codes),
    )


def _visit_has_canonical_pair(visit: dict[str, Any]) -> bool:
    eyes = visit.get("eyes")
    if not isinstance(eyes, list) or not eyes:
        return False
    for eye in eyes:
        if not isinstance(eye, dict):
            return False
        if eye.get("axial_length_mm") in (None, "") or eye.get("spherical_equivalent_D") in (None, ""):
            return False
    return True


def _qc_blocking_codes(visit: dict[str, Any]) -> set[str]:
    result = evaluate_pilot_visit_qc(visit)
    return {item.code for item in result.blocking_issues}


def load_pilot_freeze_adjudication_policy() -> dict[str, Any]:
    return _load_json(PILOT_FREEZE_ADJUDICATION_PATH)


def load_pilot_freeze_mock_request(path: str | Path) -> dict[str, Any]:
    request_path = Path(path)
    payload = _load_json(request_path)
    base_dir = request_path.parent
    if "site_opening_request_path" in payload and "site_opening_request" not in payload:
        payload["site_opening_request"] = load_pilot_site_opening_mock_audit_request(
            _resolve_path(base_dir, str(payload["site_opening_request_path"]))
        )
    return payload


def adjudicate_pilot_freeze_payload(payload: dict[str, Any]) -> PilotFreezeAdjudicationReport:
    contract = load_pilot_freeze_adjudication_policy()
    freeze_id = str(payload.get("freeze_id", "mock_freeze::unspecified"))
    site_id = str(payload["site_id"])
    if payload.get("freeze_decision_requested", True) is False:
        suitability = dict(contract["suitability_rules"]["no_freeze"])
        return PilotFreezeAdjudicationReport(
            adjudication_contract_version=str(contract["contract_version"]),
            freeze_id=freeze_id,
            site_id=site_id,
            study_subject_id=None,
            status="no_freeze",
            criteria=(
                _criterion(
                    "site_opening_status",
                    "partial",
                    "mock freeze review was not requested for this payload",
                    "freeze_decision_not_requested",
                ),
            ),
            blocking_criteria=(),
            partial_criteria=("site_opening_status",),
            suitability=suitability,
            site_opening_report={},
        )

    site_opening_request = dict(payload["site_opening_request"])
    site_opening_report = audit_pilot_site_opening_payload(site_opening_request)
    pilot_site_packet = dict(site_opening_request["pilot_site_packet"])
    packet_report = validate_pilot_site_packet_payload(pilot_site_packet)
    templates = dict(pilot_site_packet.get("templates", {}))
    baseline = dict(templates.get("baseline_visit_template", {}))
    followup = dict(templates.get("followup_visit_template", {}))
    study_subject_id = baseline.get("study_subject_id")
    harmonization_records = list(site_opening_request["site_device_qualification"].get("harmonization_records", []))
    criteria: list[PilotFreezeCriterionResult] = []

    if site_opening_report.verdict == "site_opening_blocked":
        criteria.append(
            _criterion(
                "site_opening_status",
                "blocked",
                "site opening is blocked, so a canonical mock freeze cannot be adjudicated",
                "site_opening_blocked",
            )
        )
    elif site_opening_report.verdict == "site_opening_partial":
        criteria.append(
            _criterion(
                "site_opening_status",
                "partial",
                "site opening is review-only or harmonization-limited, so the freeze remains a candidate",
                "site_opening_partial_review",
            )
        )
    else:
        criteria.append(
            _criterion(
                "site_opening_status",
                "pass",
                "site opening already passes at repo-operational mock-audit level",
            )
        )

    if not packet_report.valid:
        criteria.append(
            _criterion(
                "packet_completeness",
                "blocked",
                "pilot site packet validation failed",
                "pilot_site_packet_invalid",
            )
        )
    else:
        criteria.append(
            _criterion(
                "packet_completeness",
                "pass",
                "pilot site packet validates and the required sidecars are present",
            )
        )

    if any(item.outcome == "partial" and item.criterion_id == "site_harmonization_readiness" for item in site_opening_report.criteria):
        criteria.append(
            _criterion(
                "device_qualification_and_harmonization_sufficient",
                "partial",
                "device qualification remains review-only or harmonized-cross-stack, so the freeze stays candidate-only",
                "harmonization_review_only",
            )
        )
    elif any(item.get("harmonization_status") == "mixed_unharmonized" for item in harmonization_records if isinstance(item, dict)):
        criteria.append(
            _criterion(
                "device_qualification_and_harmonization_sufficient",
                "blocked",
                "mixed-device harmonization remains unresolved",
                "mixed_device_unharmonized",
            )
        )
    else:
        criteria.append(
            _criterion(
                "device_qualification_and_harmonization_sufficient",
                "pass",
                "device qualification and harmonization are clean enough for a mock freeze surface",
            )
        )

    same_subject = baseline.get("study_subject_id") == followup.get("study_subject_id")
    same_site = baseline.get("site_id") == followup.get("site_id") == site_id
    ordered = baseline.get("visit_order", 0) < followup.get("visit_order", 0)
    canonical_pair = _visit_has_canonical_pair(baseline) and _visit_has_canonical_pair(followup)
    if not same_subject or not same_site or not ordered or not canonical_pair:
        criteria.append(
            _criterion(
                "measurement_context_minimum",
                "blocked",
                "baseline/followup do not keep the minimum deidentified longitudinal context with canonical AL + refraction",
                "measurement_context_minimum_not_met",
            )
        )
    else:
        criteria.append(
            _criterion(
                "measurement_context_minimum",
                "pass",
                "baseline and followup keep the minimum longitudinal context and the canonical clinical pair",
            )
        )

    baseline_cyclo_complete = (
        baseline.get("refraction_context", {}).get("refraction_class") == "canonical"
        and baseline.get("refraction_context", {}).get("cycloplegia_status") == "complete"
    )
    followup_cyclo_complete = (
        followup.get("refraction_context", {}).get("refraction_class") == "canonical"
        and followup.get("refraction_context", {}).get("cycloplegia_status") == "complete"
    )
    if not baseline_cyclo_complete or not followup_cyclo_complete:
        criteria.append(
            _criterion(
                "cycloplegia_canonicality_minimum",
                "blocked",
                "canonical cycloplegic closure is missing in baseline or followup",
                "cycloplegia_minimum_not_met",
            )
        )
    else:
        criteria.append(
            _criterion(
                "cycloplegia_canonicality_minimum",
                "pass",
                "baseline and followup keep canonical cycloplegic closure",
            )
        )

    ortho_k_ok = True
    for visit in (baseline, followup):
        ortho_k = visit.get("treatment_context", {}).get("ortho_k_status", {})
        if not isinstance(ortho_k, dict):
            ortho_k_ok = False
            break
        current_or_recent_use = ortho_k.get("current_or_recent_use")
        washout_status = ortho_k.get("washout_status")
        optical_contamination_status = ortho_k.get("optical_contamination_status")
        if current_or_recent_use is True and (
            washout_status != "complete" or optical_contamination_status not in {"none", "unknown"}
        ):
            ortho_k_ok = False
            break
    if not ortho_k_ok:
        criteria.append(
            _criterion(
                "ortho_k_recovery_washout_minimum",
                "blocked",
                "ortho-k remains current/recent without clean recovered-native-eye semantics",
                "ortho_k_washout_not_clean",
            )
        )
    else:
        criteria.append(
            _criterion(
                "ortho_k_recovery_washout_minimum",
                "pass",
                "ortho-k status does not block canonical mock-freeze reading",
            )
        )

    baseline_blockers = _qc_blocking_codes(baseline)
    followup_blockers = _qc_blocking_codes(followup)
    provenance_blockers = sorted(baseline_blockers.union(followup_blockers))
    if provenance_blockers:
        criteria.append(
            _criterion(
                "provenance_sufficiency",
                "blocked",
                f"baseline/followup QC still expose blocking provenance issues: {provenance_blockers}",
                "provenance_qc_blockers_present",
            )
        )
    elif site_opening_report.partial_criteria:
        criteria.append(
            _criterion(
                "provenance_sufficiency",
                "partial",
                "QC/provenance is serialized, but the linked site-opening workflow still remains review-only",
                "provenance_review_only_via_site_opening_partial",
            )
        )
    else:
        criteria.append(
            _criterion(
                "provenance_sufficiency",
                "pass",
                "required QC and provenance flags are serialized with no blocking visit-level QC findings",
            )
        )

    blocking_criteria = tuple(item.criterion_id for item in criteria if item.outcome == "blocked")
    partial_criteria = tuple(item.criterion_id for item in criteria if item.outcome == "partial")
    if blocking_criteria:
        status: FreezeStatus = "blocked"
    elif partial_criteria:
        status = "freeze_candidate"
    else:
        status = "adjudicated_mock_freeze"
    suitability = dict(contract["suitability_rules"][status])

    return PilotFreezeAdjudicationReport(
        adjudication_contract_version=str(contract["contract_version"]),
        freeze_id=freeze_id,
        site_id=site_id,
        study_subject_id=None if study_subject_id is None else str(study_subject_id),
        status=status,
        criteria=tuple(criteria),
        blocking_criteria=blocking_criteria,
        partial_criteria=partial_criteria,
        suitability=suitability,
        site_opening_report=site_opening_report.to_json_dict(),
    )
