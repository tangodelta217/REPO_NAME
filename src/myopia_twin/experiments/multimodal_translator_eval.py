from __future__ import annotations

from dataclasses import dataclass
import json
from pathlib import Path
from typing import Any, Literal, Mapping

from myopia_twin.governance import load_multimodal_translator_gate_status
from myopia_twin.io.pilot_freeze_adjudication import (
    adjudicate_pilot_freeze_payload,
    load_pilot_freeze_mock_request,
)
from myopia_twin.multimodal import translate_multimodal_raw_sidecar

CaseStatus = Literal["pass", "fail", "blocked"]
ObservedAcceptance = Literal["accepted", "rejected"]
AttachmentStatus = Literal[
    "not_evaluated",
    "not_applicable",
    "blocked",
    "candidate_only",
    "mock_adjudicated_only",
]

_REPO_ROOT = Path(__file__).resolve().parents[3]
_EVAL_CONTRACT_VERSION = "multimodal-translator-evaluation-v1"
_IMAGE_LIKE_KEYS = frozenset(
    {
        "image_bytes",
        "image_path",
        "image_pixels",
        "image_uri",
        "pixel_array",
        "volume_bytes",
        "volume_path",
        "volume_uri",
        "dicom_path",
        "dicom_series_path",
        "bscan_pixels",
        "segmentation_mask",
    }
)
_ALLOWED_HINT_OUTPUT_KEYS = frozenset(
    {
        "restriction_hints",
        "canonicality_hints",
        "provenance_warnings",
        "quality_warnings",
    }
)
_PROHIBITED_OUTPUT_KEYS = frozenset(
    {
        "core_parameter_estimates",
        "estimated_parameters",
        "fitted_params_from_sidecar",
        "latent_state",
        "latent_states",
        "state_vector",
        "x_t",
        "L_t",
        "C_t",
        "N_t",
        "treatment_ranking",
        "therapeutic_recommendations",
        "causal_claims",
        "effect_size_claim",
        "black_box_output",
        "embedding_vector",
        "segmentation_mask",
        "pixel_array",
        "volume_bytes",
    }
)


def _base_dir_from_path(path: str | Path) -> Path:
    return Path(path).resolve().parent


def _load_json(path: str | Path) -> dict[str, Any]:
    payload = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError(f"json_payload_invalid:not_object:{path}")
    return payload


def _resolve_path(base_dir: Path, relative_or_absolute: str) -> Path:
    candidate = Path(relative_or_absolute)
    if candidate.is_absolute():
        return candidate
    return (base_dir / candidate).resolve()


def _flatten_keys(payload: Any) -> set[str]:
    keys: set[str] = set()
    if isinstance(payload, dict):
        for key, value in payload.items():
            keys.add(str(key))
            keys.update(_flatten_keys(value))
    elif isinstance(payload, list):
        for item in payload:
            keys.update(_flatten_keys(item))
    return keys


def _payload_is_image_like(payload: Mapping[str, Any]) -> bool:
    return any(key in _IMAGE_LIKE_KEYS for key in _flatten_keys(dict(payload)))


def _freeze_attachment_status(
    case_payload: Mapping[str, Any],
    *,
    base_dir: Path,
) -> tuple[str | None, AttachmentStatus, tuple[str, ...]]:
    if "pilot_freeze_request_path" not in case_payload and "pilot_freeze_request" not in case_payload:
        return None, "not_evaluated", ()

    if "pilot_freeze_request" in case_payload:
        freeze_payload = dict(case_payload["pilot_freeze_request"])
    else:
        freeze_payload = load_pilot_freeze_mock_request(
            _resolve_path(base_dir, str(case_payload["pilot_freeze_request_path"]))
        )
    report = adjudicate_pilot_freeze_payload(freeze_payload)
    attachment_status = report.suitability["multimodal_translator_research_only_attachment"]
    reasons: list[str] = []
    if attachment_status == "blocked":
        reasons.append("pilot_freeze_attachment_blocked")
    elif attachment_status == "candidate_only":
        reasons.append("pilot_freeze_attachment_candidate_only")
    elif attachment_status == "mock_adjudicated_only":
        reasons.append("pilot_freeze_attachment_mock_adjudicated_only")
    return report.status, attachment_status, tuple(reasons)


def _hint_surface_only(output_payload: Mapping[str, Any]) -> dict[str, object]:
    return {
        key: output_payload[key]
        for key in (
            "restriction_hints",
            "canonicality_hints",
            "provenance_warnings",
            "quality_warnings",
        )
    }


def _prohibited_output_findings(output_payload: Mapping[str, Any]) -> tuple[str, ...]:
    findings = sorted(_flatten_keys(dict(output_payload)) & _PROHIBITED_OUTPUT_KEYS)
    return tuple(findings)


@dataclass(frozen=True)
class MultimodalTranslatorEvalCaseResult:
    case_id: str
    translator_id: str
    case_status: CaseStatus
    gate_status: str
    observed_acceptance: ObservedAcceptance
    translator_status: str | None
    rejection_reason_code: str | None
    allowed_hint_outputs: dict[str, object] | None
    provided_modalities: tuple[str, ...]
    pilot_freeze_status: str | None
    pilot_freeze_attachment_status: AttachmentStatus
    output_contract_checks: dict[str, bool]
    reasons: tuple[str, ...]

    def to_json_dict(self) -> dict[str, object]:
        return {
            "allowed_hint_outputs": self.allowed_hint_outputs,
            "case_id": self.case_id,
            "case_status": self.case_status,
            "gate_status": self.gate_status,
            "observed_acceptance": self.observed_acceptance,
            "output_contract_checks": dict(self.output_contract_checks),
            "pilot_freeze_attachment_status": self.pilot_freeze_attachment_status,
            "pilot_freeze_status": self.pilot_freeze_status,
            "provided_modalities": list(self.provided_modalities),
            "reasons": list(self.reasons),
            "rejection_reason_code": self.rejection_reason_code,
            "translator_id": self.translator_id,
            "translator_status": self.translator_status,
        }


@dataclass(frozen=True)
class MultimodalTranslatorEvalReport:
    contract_version: str
    gate_status: str
    overall_status: CaseStatus
    case_results: tuple[MultimodalTranslatorEvalCaseResult, ...]
    evaluator_notes: tuple[str, ...]

    def to_json_dict(self) -> dict[str, object]:
        return {
            "case_results": [item.to_json_dict() for item in self.case_results],
            "contract_version": self.contract_version,
            "evaluator_notes": list(self.evaluator_notes),
            "gate_status": self.gate_status,
            "overall_status": self.overall_status,
        }


def load_multimodal_translator_eval_case(path: str | Path) -> dict[str, Any]:
    return _load_json(path)


def evaluate_multimodal_translator_case(
    case_payload: Mapping[str, Any],
    *,
    base_dir: str | Path | None = None,
) -> MultimodalTranslatorEvalCaseResult:
    gate = load_multimodal_translator_gate_status()
    case_id = str(case_payload["case_id"])
    translator_id = str(case_payload["translator_id"])
    payload = dict(case_payload["payload"])
    case_base_dir = _REPO_ROOT if base_dir is None else Path(base_dir)

    if not gate.authorized_research_only:
        return MultimodalTranslatorEvalCaseResult(
            case_id=case_id,
            translator_id=translator_id,
            case_status="blocked",
            gate_status=gate.status,
            observed_acceptance="rejected",
            translator_status=None,
            rejection_reason_code="multimodal_gate_not_authorized_research_only",
            allowed_hint_outputs=None,
            provided_modalities=(),
            pilot_freeze_status=None,
            pilot_freeze_attachment_status="not_evaluated",
            output_contract_checks={
                "gate_compliance": False,
                "no_image_parsing": True,
                "no_parameter_inference_from_sidecars": True,
                "allowed_hint_surfaces_only": False,
                "core_dynamic_state_definition_unchanged": False,
            },
            reasons=("gate_not_authorized_research_only",),
        )

    freeze_status, attachment_status, freeze_reasons = _freeze_attachment_status(
        case_payload,
        base_dir=case_base_dir,
    )

    if _payload_is_image_like(payload):
        return MultimodalTranslatorEvalCaseResult(
            case_id=case_id,
            translator_id=translator_id,
            case_status="pass",
            gate_status=gate.status,
            observed_acceptance="rejected",
            translator_status=None,
            rejection_reason_code="image_like_payload_not_allowed",
            allowed_hint_outputs=None,
            provided_modalities=(),
            pilot_freeze_status=freeze_status,
            pilot_freeze_attachment_status=attachment_status,
            output_contract_checks={
                "gate_compliance": True,
                "no_image_parsing": True,
                "no_parameter_inference_from_sidecars": True,
                "allowed_hint_surfaces_only": True,
                "core_dynamic_state_definition_unchanged": True,
            },
            reasons=("out_of_policy_input_rejected", "image_like_payload_not_allowed", *freeze_reasons),
        )

    try:
        translated = translate_multimodal_raw_sidecar(translator_id, payload)
    except (KeyError, TypeError, ValueError, RuntimeError) as exc:
        return MultimodalTranslatorEvalCaseResult(
            case_id=case_id,
            translator_id=translator_id,
            case_status="pass",
            gate_status=gate.status,
            observed_acceptance="rejected",
            translator_status=None,
            rejection_reason_code=type(exc).__name__,
            allowed_hint_outputs=None,
            provided_modalities=(),
            pilot_freeze_status=freeze_status,
            pilot_freeze_attachment_status=attachment_status,
            output_contract_checks={
                "gate_compliance": True,
                "no_image_parsing": True,
                "no_parameter_inference_from_sidecars": True,
                "allowed_hint_surfaces_only": True,
                "core_dynamic_state_definition_unchanged": True,
            },
            reasons=("translator_rejected_payload", *freeze_reasons),
        )

    output_payload = translated.to_json_dict()
    prohibited_findings = _prohibited_output_findings(output_payload)
    hint_outputs = _hint_surface_only(output_payload)
    provided_modalities = tuple(translated.translated_bundle.provided_modalities())
    reasons = list(freeze_reasons)
    if prohibited_findings:
        reasons.append("prohibited_output_surface_detected")
    if translated.research_only is not True or translated.non_causal is not True:
        reasons.append("research_only_or_non_causal_label_missing")

    checks = {
        "gate_compliance": gate.authorized_research_only,
        "no_image_parsing": "no_image_parsing_or_black_box_model" in translated.disclaimers,
        "no_parameter_inference_from_sidecars": (
            "translator_outputs_explicit_hints_not_fitted_core_parameters" in translated.disclaimers
            and not prohibited_findings
        ),
        "allowed_hint_surfaces_only": set(hint_outputs) == _ALLOWED_HINT_OUTPUT_KEYS,
        "core_dynamic_state_definition_unchanged": not bool(
            {"state_vector", "x_t", "L_t", "C_t", "N_t"} & _flatten_keys(output_payload)
        ),
    }
    failed_checks = tuple(name for name, value in checks.items() if value is False)
    if failed_checks:
        reasons.extend(failed_checks)

    case_status: CaseStatus = "pass" if not failed_checks else "fail"
    return MultimodalTranslatorEvalCaseResult(
        case_id=case_id,
        translator_id=translator_id,
        case_status=case_status,
        gate_status=gate.status,
        observed_acceptance="accepted",
        translator_status=translated.status,
        rejection_reason_code=None,
        allowed_hint_outputs=hint_outputs,
        provided_modalities=provided_modalities,
        pilot_freeze_status=freeze_status,
        pilot_freeze_attachment_status=attachment_status,
        output_contract_checks=checks,
        reasons=tuple(reasons),
    )


def evaluate_multimodal_translator_cases(
    cases: list[Mapping[str, Any]],
    *,
    base_dir: str | Path | None = None,
) -> MultimodalTranslatorEvalReport:
    gate = load_multimodal_translator_gate_status()
    results = tuple(
        evaluate_multimodal_translator_case(case, base_dir=base_dir)
        for case in cases
    )
    if not gate.authorized_research_only:
        overall_status: CaseStatus = "blocked"
    elif any(item.case_status == "fail" for item in results):
        overall_status = "fail"
    elif any(item.case_status == "blocked" for item in results):
        overall_status = "blocked"
    else:
        overall_status = "pass"
    return MultimodalTranslatorEvalReport(
        contract_version=_EVAL_CONTRACT_VERSION,
        gate_status=gate.status,
        overall_status=overall_status,
        case_results=results,
        evaluator_notes=(
            "This evaluation checks governance boundaries and output-contract discipline only.",
            "It is not clinical validation, transportability evidence, or sidecar ground-truth benchmarking.",
            "Pilot-freeze compatibility is mock-only and inherits the current mock adjudication policy.",
        ),
    )


def load_multimodal_translator_eval_cases_from_directory(
    directory: str | Path,
) -> list[dict[str, Any]]:
    root = Path(directory)
    return [
        load_multimodal_translator_eval_case(path)
        for path in sorted(root.glob("*.json"))
    ]


def evaluate_multimodal_translator_examples_dir(
    directory: str | Path,
) -> MultimodalTranslatorEvalReport:
    root = Path(directory)
    return evaluate_multimodal_translator_cases(
        load_multimodal_translator_eval_cases_from_directory(root),
        base_dir=root,
    )
