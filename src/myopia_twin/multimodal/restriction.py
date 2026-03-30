from __future__ import annotations

from dataclasses import replace

from myopia_twin.inference.profile_boxes import FeasibleBoxes, ParameterInterval
from myopia_twin.multimodal.risk_heads import build_multimodal_risk_heads
from myopia_twin.multimodal.schemas import (
    ChoroidCviSidecar,
    FeasibleSetContractionMetadata,
    FundusPosteriorSegmentSidecar,
    MultimodalCanonicalityStatus,
    MultimodalRestrictionResult,
    MultimodalSidecarBundle,
    ParameterContractionMetadata,
    ParameterRestrictionHint,
    PosteriorContourSidecar,
)

_PARAMETER_ORDER = (
    "mu0_mm_per_month",
    "q_eff_per_month",
    "response_gain_mm_per_month",
)


def _interval_width(interval: ParameterInterval | None) -> float | None:
    if interval is None:
        return None
    return interval.width


def _total_width(boxes: FeasibleBoxes | None) -> float | None:
    if boxes is None:
        return None
    widths = [
        interval.width
        for interval in (
            boxes.mu0_mm_per_month,
            boxes.q_eff_per_month,
            boxes.response_gain_mm_per_month,
        )
        if interval is not None
    ]
    if not widths:
        return None
    return sum(widths)


def _intersect_intervals(
    base_interval: ParameterInterval | None,
    hint_interval: ParameterInterval | None,
) -> ParameterInterval | None:
    if base_interval is None:
        return None
    if hint_interval is None:
        return base_interval
    lower = max(base_interval.lower, hint_interval.lower)
    upper = min(base_interval.upper, hint_interval.upper)
    if upper < lower:
        return None
    return ParameterInterval(lower=lower, upper=upper)


def _scaled_width_ratio(
    *,
    original_ratio: float | None,
    original_interval: ParameterInterval | None,
    contracted_interval: ParameterInterval | None,
) -> float | None:
    if original_ratio is None or original_interval is None or contracted_interval is None:
        return original_ratio
    if original_interval.width <= 0.0:
        return original_ratio
    return original_ratio * (contracted_interval.width / original_interval.width)


def _collect_hints(
    sidecars: MultimodalSidecarBundle,
) -> tuple[dict[str, ParameterInterval], tuple[str, ...], tuple[str, ...]]:
    hints: dict[str, ParameterInterval] = {}
    provenance_warnings: list[str] = []
    low_confidence_reasons: list[str] = []

    for name, sidecar in (
        ("choroid_cvi", sidecars.choroid_cvi),
        ("posterior_contour", sidecars.posterior_contour),
        ("fundus_posterior_segment", sidecars.fundus_posterior_segment),
    ):
        if sidecar is None:
            continue
        if sidecar.provenance_complete is False:
            provenance_warnings.append(f"{name}_provenance_incomplete")
            low_confidence_reasons.append(f"{name}_provenance_incomplete")
            continue
        if sidecar.acquisition_quality == "unusable":
            provenance_warnings.append(f"{name}_acquisition_unusable")
            low_confidence_reasons.append(f"{name}_acquisition_unusable")
            continue
        if sidecar.acquisition_quality in {"limited", "unknown"}:
            low_confidence_reasons.append(f"{name}_acquisition_limited")

        for hint in sidecar.restriction_hints:
            current = hints.get(hint.parameter_name)
            candidate = hint.as_interval()
            hints[hint.parameter_name] = (
                candidate if current is None else _intersect_intervals(current, candidate)
            )

    return hints, tuple(sorted(set(provenance_warnings))), tuple(sorted(set(low_confidence_reasons)))


def _canonicality_from_sidecars(
    sidecars: MultimodalSidecarBundle,
) -> tuple[MultimodalCanonicalityStatus, tuple[str, ...]]:
    reasons: list[str] = []
    status: MultimodalCanonicalityStatus = "unchanged"

    posterior: PosteriorContourSidecar | None = sidecars.posterior_contour
    fundus: FundusPosteriorSegmentSidecar | None = sidecars.fundus_posterior_segment
    choroid: ChoroidCviSidecar | None = sidecars.choroid_cvi

    if posterior is not None:
        if (
            posterior.contour_class == "pathologic_like"
            or posterior.posterior_staphyloma_suspected == "present"
        ):
            status = "restricted"
            reasons.append("posterior_contour_requires_structural_claim_review")
        elif posterior.contour_class == "borderline_irregular":
            if status == "unchanged":
                status = "review_required"
            reasons.append("posterior_contour_borderline_review_required")

    if fundus is not None:
        if fundus.posterior_pole_concern == "present":
            status = "restricted"
            reasons.append("fundus_posterior_pole_concern_restricts_primary_claims")
        elif (
            fundus.tessellation_class == "marked"
            or fundus.peripapillary_atrophy == "present"
        ):
            if status == "unchanged":
                status = "review_required"
            reasons.append("fundus_markers_require_review")

    if choroid is not None and choroid.acquisition_quality in {"limited", "unknown"}:
        if status == "unchanged":
            status = "review_required"
        reasons.append("choroid_sidecar_quality_review_required")

    return status, tuple(sorted(set(reasons)))


def _parameter_metadata(
    *,
    parameter_name: str,
    original_interval: ParameterInterval | None,
    hint_interval: ParameterInterval | None,
    contracted_interval: ParameterInterval | None,
) -> ParameterContractionMetadata:
    if original_interval is None:
        direction = "not_supported"
    elif contracted_interval is None:
        direction = "emptied"
    elif hint_interval is None or contracted_interval == original_interval:
        direction = "unchanged"
    else:
        direction = "narrowed"
    return ParameterContractionMetadata(
        parameter_name=parameter_name,
        original_interval=original_interval,
        hint_interval=hint_interval,
        contracted_interval=contracted_interval,
        direction=direction,
        width_before=_interval_width(original_interval),
        width_after=_interval_width(contracted_interval),
    )


def apply_multimodal_restrictions(
    base_boxes: FeasibleBoxes | None,
    sidecars: MultimodalSidecarBundle,
    *,
    attach_risk_heads: bool = True,
) -> MultimodalRestrictionResult:
    canonicality_status, canonicality_reasons = _canonicality_from_sidecars(sidecars)
    if base_boxes is None:
        empty_metadata = FeasibleSetContractionMetadata(
            feasible_set_contracted=False,
            empty_after_restriction=False,
            contracted_parameter_count=0,
            applied_hint_count=0,
            total_width_before=None,
            total_width_after=None,
            parameter_metadata=(),
        )
        risk_head_outputs = (
            ()
            if not attach_risk_heads
            else build_multimodal_risk_heads(sidecars).heads
        )
        return MultimodalRestrictionResult(
            status=("not_provided" if not sidecars.has_any_sidecar() else "low_confidence"),
            canonicality_status=canonicality_status,
            original_boxes=None,
            contracted_boxes=None,
            sidecars=sidecars,
            contraction_metadata=empty_metadata,
            restriction_reasons=canonicality_reasons,
            provenance_warnings=(),
            low_confidence_reasons=(() if sidecars.has_any_sidecar() else ()),
            risk_head_outputs=risk_head_outputs,
            disclaimers=(
                "multimodal_restriction_is_auxiliary_and_does_not_change_core_dynamics",
                "multimodal_contraction_is_model_conditioned_not_causal",
                "sidecars_may_restrict_canonicality_or_feasible_sets_but_do_not_create_new_latent_states",
            ),
        )

    hints, provenance_warnings, low_confidence_reasons = _collect_hints(sidecars)

    contracted_mu0 = _intersect_intervals(base_boxes.mu0_mm_per_month, hints.get("mu0_mm_per_month"))
    contracted_q_eff = _intersect_intervals(base_boxes.q_eff_per_month, hints.get("q_eff_per_month"))
    contracted_xi = _intersect_intervals(
        base_boxes.response_gain_mm_per_month,
        hints.get("response_gain_mm_per_month"),
    )

    parameter_metadata = (
        _parameter_metadata(
            parameter_name="mu0_mm_per_month",
            original_interval=base_boxes.mu0_mm_per_month,
            hint_interval=hints.get("mu0_mm_per_month"),
            contracted_interval=contracted_mu0,
        ),
        _parameter_metadata(
            parameter_name="q_eff_per_month",
            original_interval=base_boxes.q_eff_per_month,
            hint_interval=hints.get("q_eff_per_month"),
            contracted_interval=contracted_q_eff,
        ),
        _parameter_metadata(
            parameter_name="response_gain_mm_per_month",
            original_interval=base_boxes.response_gain_mm_per_month,
            hint_interval=hints.get("response_gain_mm_per_month"),
            contracted_interval=contracted_xi,
        ),
    )

    if any(
        item.direction == "emptied"
        for item in parameter_metadata
        if item.original_interval is not None
    ):
        risk_head_outputs = (
            ()
            if not attach_risk_heads
            else build_multimodal_risk_heads(sidecars).heads
        )
        return MultimodalRestrictionResult(
            status="blocked",
            canonicality_status=canonicality_status,
            original_boxes=base_boxes,
            contracted_boxes=None,
            sidecars=sidecars,
            contraction_metadata=FeasibleSetContractionMetadata(
                feasible_set_contracted=False,
                empty_after_restriction=True,
                contracted_parameter_count=0,
                applied_hint_count=len(hints),
                total_width_before=_total_width(base_boxes),
                total_width_after=None,
                parameter_metadata=parameter_metadata,
            ),
            restriction_reasons=tuple(
                sorted(
                    set(canonicality_reasons).union(
                        {
                            f"multimodal_hint_conflicts_with_feasible_box_{item.parameter_name}"
                            for item in parameter_metadata
                            if item.direction == "emptied"
                        }
                    )
                )
            ),
            provenance_warnings=provenance_warnings,
            low_confidence_reasons=tuple(
                sorted(set(low_confidence_reasons).union({"multimodal_hint_conflict"}))
            ),
            risk_head_outputs=risk_head_outputs,
            disclaimers=(
                "multimodal_restriction_is_auxiliary_and_does_not_change_core_dynamics",
                "multimodal_contraction_is_model_conditioned_not_causal",
                "sidecars_may_restrict_canonicality_or_feasible_sets_but_do_not_create_new_latent_states",
            ),
        )

    contracted_boxes = replace(
        base_boxes,
        mu0_mm_per_month=contracted_mu0,
        q_eff_per_month=contracted_q_eff,
        response_gain_mm_per_month=contracted_xi,
        mu0_width_ratio=_scaled_width_ratio(
            original_ratio=base_boxes.mu0_width_ratio,
            original_interval=base_boxes.mu0_mm_per_month,
            contracted_interval=contracted_mu0,
        ),
        q_eff_width_ratio=_scaled_width_ratio(
            original_ratio=base_boxes.q_eff_width_ratio,
            original_interval=base_boxes.q_eff_per_month,
            contracted_interval=contracted_q_eff,
        ),
        response_gain_width_ratio=_scaled_width_ratio(
            original_ratio=base_boxes.response_gain_width_ratio,
            original_interval=base_boxes.response_gain_mm_per_month,
            contracted_interval=contracted_xi,
        ),
    )
    contraction_metadata = FeasibleSetContractionMetadata(
        feasible_set_contracted=any(item.direction == "narrowed" for item in parameter_metadata),
        empty_after_restriction=False,
        contracted_parameter_count=sum(item.direction == "narrowed" for item in parameter_metadata),
        applied_hint_count=len(hints),
        total_width_before=_total_width(base_boxes),
        total_width_after=_total_width(contracted_boxes),
        parameter_metadata=parameter_metadata,
    )
    if not sidecars.has_any_sidecar():
        status = "not_provided"
    elif low_confidence_reasons:
        status = "low_confidence"
    else:
        status = "supported"

    risk_head_outputs = ()
    if attach_risk_heads:
        risk_head_outputs = build_multimodal_risk_heads(sidecars).heads

    return MultimodalRestrictionResult(
        status=status,
        canonicality_status=canonicality_status,
        original_boxes=base_boxes,
        contracted_boxes=contracted_boxes,
        sidecars=sidecars,
        contraction_metadata=contraction_metadata,
        restriction_reasons=canonicality_reasons,
        provenance_warnings=provenance_warnings,
        low_confidence_reasons=tuple(sorted(set(low_confidence_reasons))),
        risk_head_outputs=risk_head_outputs,
        disclaimers=(
            "multimodal_restriction_is_auxiliary_and_does_not_change_core_dynamics",
            "multimodal_contraction_is_model_conditioned_not_causal",
            "sidecars_may_restrict_canonicality_or_feasible_sets_but_do_not_create_new_latent_states",
        ),
    )
