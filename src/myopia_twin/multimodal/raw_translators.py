from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Literal, Mapping

from myopia_twin.multimodal.schemas import (
    ChoroidCviSidecar,
    ChoroidInterpretation,
    CviInterpretation,
    MultimodalCanonicalityStatus,
    MultimodalSidecarBundle,
    ParameterRestrictionHint,
    PosteriorContourClass,
    PosteriorContourSidecar,
    SidecarQuality,
)

ResearchOnlyTranslatorStatus = Literal["supported", "low_confidence", "blocked"]

_RESEARCH_ONLY_TRANSLATOR_DISCLAIMERS = (
    "research_only_raw_translator_output",
    "non_causal_translator_output",
    "translator_outputs_explicit_hints_not_fitted_core_parameters",
    "translator_accepts_only_summarized_or_raw_light_sidecars_with_pretyped_interpretations",
    "no_image_parsing_or_black_box_model",
)
_CHOROID_TRANSLATOR_ID = "summarized_choroid_oct_v1"
_POSTERIOR_CONTOUR_TRANSLATOR_ID = "summarized_posterior_contour_v1"
_CHOROID_PROVENANCE_LABEL = "summarized_choroid_translator_research_only_v1"


def _require_str(payload: Mapping[str, Any], key: str) -> str:
    value = payload[key]
    if not isinstance(value, str):
        raise TypeError(f"{key} must be a string")
    return value


def _require_bool(payload: Mapping[str, Any], key: str) -> bool:
    value = payload[key]
    if not isinstance(value, bool):
        raise TypeError(f"{key} must be a boolean")
    return value


def _optional_float(payload: Mapping[str, Any], key: str) -> float | None:
    value = payload.get(key)
    if value is None:
        return None
    if isinstance(value, int | float):
        return float(value)
    raise TypeError(f"{key} must be numeric or null")


@dataclass(frozen=True)
class SummarizedChoroidRawLightPayload:
    source_id: str
    acquisition_quality: SidecarQuality
    provenance_complete: bool
    choroid_thickness_um: float | None = None
    cvi: float | None = None
    thickness_interpretation: ChoroidInterpretation = "unknown"
    cvi_interpretation: CviInterpretation = "unknown"

    @classmethod
    def from_mapping(cls, payload: Mapping[str, Any]) -> SummarizedChoroidRawLightPayload:
        return cls(
            source_id=_require_str(payload, "source_id"),
            acquisition_quality=_require_str(payload, "acquisition_quality"),
            provenance_complete=_require_bool(payload, "provenance_complete"),
            choroid_thickness_um=_optional_float(payload, "choroid_thickness_um"),
            cvi=_optional_float(payload, "cvi"),
            thickness_interpretation=_require_str(payload, "thickness_interpretation"),
            cvi_interpretation=_require_str(payload, "cvi_interpretation"),
        )


@dataclass(frozen=True)
class SummarizedPosteriorContourRawLightPayload:
    source_id: str
    acquisition_quality: SidecarQuality
    provenance_complete: bool
    contour_class: PosteriorContourClass = "unknown"
    posterior_staphyloma_suspected: Literal["absent", "present", "unknown"] = "unknown"

    @classmethod
    def from_mapping(
        cls,
        payload: Mapping[str, Any],
    ) -> SummarizedPosteriorContourRawLightPayload:
        return cls(
            source_id=_require_str(payload, "source_id"),
            acquisition_quality=_require_str(payload, "acquisition_quality"),
            provenance_complete=_require_bool(payload, "provenance_complete"),
            contour_class=_require_str(payload, "contour_class"),
            posterior_staphyloma_suspected=_require_str(payload, "posterior_staphyloma_suspected"),
        )


@dataclass(frozen=True)
class ResearchOnlyTranslatorOutput:
    translator_id: str
    accepted_input_kind: str
    status: ResearchOnlyTranslatorStatus
    research_only: bool
    non_causal: bool
    translated_bundle: MultimodalSidecarBundle
    restriction_hints: tuple[ParameterRestrictionHint, ...]
    canonicality_status_hint: MultimodalCanonicalityStatus
    canonicality_hints: tuple[str, ...]
    quality_warnings: tuple[str, ...]
    provenance_warnings: tuple[str, ...]
    disclaimers: tuple[str, ...]

    @property
    def risk_head_input_bundle(self) -> MultimodalSidecarBundle:
        return self.translated_bundle

    def to_json_dict(self) -> dict[str, object]:
        return {
            "accepted_input_kind": self.accepted_input_kind,
            "canonicality_hints": list(self.canonicality_hints),
            "canonicality_status_hint": self.canonicality_status_hint,
            "disclaimers": list(self.disclaimers),
            "non_causal": self.non_causal,
            "provenance_warnings": list(self.provenance_warnings),
            "quality_warnings": list(self.quality_warnings),
            "research_only": self.research_only,
            "restriction_hints": [item.to_json_dict() for item in self.restriction_hints],
            "risk_head_input_modalities": list(self.translated_bundle.provided_modalities()),
            "status": self.status,
            "translated_bundle": self.translated_bundle.to_json_dict(),
            "translator_id": self.translator_id,
        }


def _translation_status(
    *,
    acquisition_quality: SidecarQuality,
    provenance_complete: bool,
) -> tuple[ResearchOnlyTranslatorStatus, tuple[str, ...], tuple[str, ...]]:
    quality_warnings: list[str] = []
    provenance_warnings: list[str] = []
    status: ResearchOnlyTranslatorStatus = "supported"

    if acquisition_quality == "unusable":
        return "blocked", ("acquisition_quality_unusable",), ()
    if acquisition_quality in {"limited", "unknown"}:
        quality_warnings.append("acquisition_quality_limited")
        status = "low_confidence"
    if provenance_complete is False:
        provenance_warnings.append("provenance_incomplete")
        status = "low_confidence"
    return status, tuple(quality_warnings), tuple(provenance_warnings)


def _choroid_restriction_hints(
    payload: SummarizedChoroidRawLightPayload,
) -> tuple[ParameterRestrictionHint, ...]:
    if payload.acquisition_quality != "usable" or payload.provenance_complete is False:
        return ()

    hints: list[ParameterRestrictionHint] = []
    if payload.thickness_interpretation == "thin_for_context":
        hints.append(
            ParameterRestrictionHint(
                parameter_name="mu0_mm_per_month",
                lower=0.015,
                upper=0.040,
                rationale=(
                    "Research-only hint envelope authored from an already-categorized choroid summary; "
                    "this is not fitted core-parameter inference."
                ),
                provenance_label=_CHOROID_PROVENANCE_LABEL,
            )
        )
    if payload.cvi_interpretation == "low_for_context":
        hints.append(
            ParameterRestrictionHint(
                parameter_name="q_eff_per_month",
                lower=0.150,
                upper=0.450,
                rationale=(
                    "Research-only hint envelope authored from an already-categorized CVI summary; "
                    "this is not fitted core-parameter inference."
                ),
                provenance_label=_CHOROID_PROVENANCE_LABEL,
            )
        )
    return tuple(hints)


def translate_summarized_choroid_sidecar(
    payload: SummarizedChoroidRawLightPayload | Mapping[str, Any],
) -> ResearchOnlyTranslatorOutput:
    normalized = (
        payload
        if isinstance(payload, SummarizedChoroidRawLightPayload)
        else SummarizedChoroidRawLightPayload.from_mapping(payload)
    )
    status, quality_warnings, provenance_warnings = _translation_status(
        acquisition_quality=normalized.acquisition_quality,
        provenance_complete=normalized.provenance_complete,
    )
    restriction_hints = _choroid_restriction_hints(normalized)
    canonicality_status_hint: MultimodalCanonicalityStatus = (
        "review_required" if quality_warnings else "unchanged"
    )
    canonicality_hints = (
        ("choroid_sidecar_quality_review_required",)
        if quality_warnings
        else ()
    )
    translated_sidecar = ChoroidCviSidecar(
        source_id=normalized.source_id,
        acquisition_quality=normalized.acquisition_quality,
        provenance_complete=normalized.provenance_complete,
        choroid_thickness_um=normalized.choroid_thickness_um,
        cvi=normalized.cvi,
        thickness_interpretation=normalized.thickness_interpretation,
        cvi_interpretation=normalized.cvi_interpretation,
        restriction_hints=restriction_hints,
    )
    return ResearchOnlyTranslatorOutput(
        translator_id=_CHOROID_TRANSLATOR_ID,
        accepted_input_kind="summarized_or_raw_light_choroid_sidecar_with_pretyped_interpretations",
        status=status,
        research_only=True,
        non_causal=True,
        translated_bundle=MultimodalSidecarBundle(choroid_cvi=translated_sidecar),
        restriction_hints=restriction_hints,
        canonicality_status_hint=canonicality_status_hint,
        canonicality_hints=canonicality_hints,
        quality_warnings=quality_warnings,
        provenance_warnings=provenance_warnings,
        disclaimers=_RESEARCH_ONLY_TRANSLATOR_DISCLAIMERS,
    )


def translate_summarized_posterior_contour_sidecar(
    payload: SummarizedPosteriorContourRawLightPayload | Mapping[str, Any],
) -> ResearchOnlyTranslatorOutput:
    normalized = (
        payload
        if isinstance(payload, SummarizedPosteriorContourRawLightPayload)
        else SummarizedPosteriorContourRawLightPayload.from_mapping(payload)
    )
    status, quality_warnings, provenance_warnings = _translation_status(
        acquisition_quality=normalized.acquisition_quality,
        provenance_complete=normalized.provenance_complete,
    )
    canonicality_hints: tuple[str, ...]
    canonicality_status_hint: MultimodalCanonicalityStatus
    if (
        normalized.contour_class == "pathologic_like"
        or normalized.posterior_staphyloma_suspected == "present"
    ):
        canonicality_status_hint = "restricted"
        canonicality_hints = ("posterior_contour_requires_structural_claim_review",)
    elif normalized.contour_class == "borderline_irregular":
        canonicality_status_hint = "review_required"
        canonicality_hints = ("posterior_contour_borderline_review_required",)
    else:
        canonicality_status_hint = "unchanged"
        canonicality_hints = ()

    if quality_warnings and canonicality_status_hint == "unchanged":
        canonicality_status_hint = "review_required"
        canonicality_hints = ("posterior_contour_quality_review_required",)

    translated_sidecar = PosteriorContourSidecar(
        source_id=normalized.source_id,
        acquisition_quality=normalized.acquisition_quality,
        provenance_complete=normalized.provenance_complete,
        contour_class=normalized.contour_class,
        posterior_staphyloma_suspected=normalized.posterior_staphyloma_suspected,
        restriction_hints=(),
    )
    return ResearchOnlyTranslatorOutput(
        translator_id=_POSTERIOR_CONTOUR_TRANSLATOR_ID,
        accepted_input_kind="summarized_or_raw_light_posterior_contour_sidecar",
        status=status,
        research_only=True,
        non_causal=True,
        translated_bundle=MultimodalSidecarBundle(posterior_contour=translated_sidecar),
        restriction_hints=(),
        canonicality_status_hint=canonicality_status_hint,
        canonicality_hints=canonicality_hints,
        quality_warnings=quality_warnings,
        provenance_warnings=provenance_warnings,
        disclaimers=_RESEARCH_ONLY_TRANSLATOR_DISCLAIMERS,
    )
