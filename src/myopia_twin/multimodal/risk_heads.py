from __future__ import annotations

from myopia_twin.multimodal.schemas import (
    ChoroidCviSidecar,
    FundusPosteriorSegmentSidecar,
    MultimodalRestrictionStatus,
    MultimodalRiskHeadBundle,
    MultimodalSidecarBundle,
    PosteriorContourSidecar,
    RiskHeadEvidence,
    RiskHeadOutput,
)


def _score(points: int, available: int) -> float | None:
    if available <= 0:
        return None
    return points / available


def _tier(points: int) -> str:
    if points >= 2:
        return "high"
    if points >= 1:
        return "monitor"
    return "low"


def _sidecar_status(
    *,
    provided: bool,
    acquisition_quality: str | None,
    provenance_complete: bool | None,
) -> tuple[str, tuple[str, ...]]:
    if not provided:
        return "not_provided", ()
    warnings: list[str] = []
    if acquisition_quality == "unusable":
        return "blocked", ("acquisition_quality_unusable",)
    if provenance_complete is False:
        warnings.append("provenance_incomplete")
    if acquisition_quality in {"limited", "unknown"}:
        warnings.append("acquisition_quality_limited")
    if warnings:
        return "low_confidence", tuple(sorted(set(warnings)))
    return "supported", ()


def _choroid_head(sidecar: ChoroidCviSidecar | None) -> RiskHeadOutput:
    status, warnings = _sidecar_status(
        provided=sidecar is not None,
        acquisition_quality=None if sidecar is None else sidecar.acquisition_quality,
        provenance_complete=None if sidecar is None else sidecar.provenance_complete,
    )
    if sidecar is None:
        return RiskHeadOutput(
            head_name="choroid_cvi_risk",
            status="not_provided",
            risk_tier="indeterminate",
            score=None,
            supporting_evidence=(),
            warnings=(),
            disclaimer="Rule-based multimodal head for research only; not a causal or clinical claim.",
        )

    evidence: list[RiskHeadEvidence] = []
    points = 0
    available = 0
    if sidecar.thickness_interpretation != "unknown":
        available += 1
        evidence.append(
            RiskHeadEvidence(
                code="choroid_thickness_interpretation",
                summary="Choroidal thickness interpretation contributes to a separate multimodal risk head.",
                observed_value=sidecar.thickness_interpretation,
            )
        )
        if sidecar.thickness_interpretation == "thin_for_context":
            points += 1
    if sidecar.cvi_interpretation != "unknown":
        available += 1
        evidence.append(
            RiskHeadEvidence(
                code="cvi_interpretation",
                summary="CVI interpretation contributes to a separate multimodal risk head.",
                observed_value=sidecar.cvi_interpretation,
            )
        )
        if sidecar.cvi_interpretation == "low_for_context":
            points += 1

    return RiskHeadOutput(
        head_name="choroid_cvi_risk",
        status=status,
        risk_tier=("indeterminate" if available == 0 else _tier(points)),
        score=_score(points, available),
        supporting_evidence=tuple(evidence),
        warnings=warnings,
        disclaimer="Rule-based multimodal head for research only; not a causal or clinical claim.",
    )


def _posterior_contour_head(sidecar: PosteriorContourSidecar | None) -> RiskHeadOutput:
    status, warnings = _sidecar_status(
        provided=sidecar is not None,
        acquisition_quality=None if sidecar is None else sidecar.acquisition_quality,
        provenance_complete=None if sidecar is None else sidecar.provenance_complete,
    )
    if sidecar is None:
        return RiskHeadOutput(
            head_name="posterior_contour_risk",
            status="not_provided",
            risk_tier="indeterminate",
            score=None,
            supporting_evidence=(),
            warnings=(),
            disclaimer="Rule-based multimodal head for research only; not a causal or clinical claim.",
        )

    evidence: list[RiskHeadEvidence] = []
    points = 0
    available = 0
    if sidecar.contour_class != "unknown":
        available += 1
        evidence.append(
            RiskHeadEvidence(
                code="posterior_contour_class",
                summary="Posterior contour class contributes to a separate multimodal risk head.",
                observed_value=sidecar.contour_class,
            )
        )
        if sidecar.contour_class == "borderline_irregular":
            points += 1
        elif sidecar.contour_class == "pathologic_like":
            points += 2
    if sidecar.posterior_staphyloma_suspected != "unknown":
        available += 1
        evidence.append(
            RiskHeadEvidence(
                code="posterior_staphyloma_suspected",
                summary="Posterior staphyloma suspicion contributes to a separate multimodal risk head.",
                observed_value=sidecar.posterior_staphyloma_suspected,
            )
        )
        if sidecar.posterior_staphyloma_suspected == "present":
            points += 2

    if available == 0:
        tier = "indeterminate"
    elif points >= 2:
        tier = "high"
    elif points >= 1:
        tier = "monitor"
    else:
        tier = "low"

    return RiskHeadOutput(
        head_name="posterior_contour_risk",
        status=status,
        risk_tier=tier,
        score=_score(min(points, available), available),
        supporting_evidence=tuple(evidence),
        warnings=warnings,
        disclaimer="Rule-based multimodal head for research only; not a causal or clinical claim.",
    )


def _fundus_head(sidecar: FundusPosteriorSegmentSidecar | None) -> RiskHeadOutput:
    status, warnings = _sidecar_status(
        provided=sidecar is not None,
        acquisition_quality=None if sidecar is None else sidecar.acquisition_quality,
        provenance_complete=None if sidecar is None else sidecar.provenance_complete,
    )
    if sidecar is None:
        return RiskHeadOutput(
            head_name="fundus_posterior_segment_risk",
            status="not_provided",
            risk_tier="indeterminate",
            score=None,
            supporting_evidence=(),
            warnings=(),
            disclaimer="Rule-based multimodal head for research only; not a causal or clinical claim.",
        )

    evidence: list[RiskHeadEvidence] = []
    points = 0
    available = 0
    if sidecar.tessellation_class != "unknown":
        available += 1
        evidence.append(
            RiskHeadEvidence(
                code="tessellation_class",
                summary="Fundus tessellation class contributes to a separate multimodal risk head.",
                observed_value=sidecar.tessellation_class,
            )
        )
        if sidecar.tessellation_class == "mild":
            points += 1
        elif sidecar.tessellation_class == "marked":
            points += 2
    if sidecar.peripapillary_atrophy != "unknown":
        available += 1
        evidence.append(
            RiskHeadEvidence(
                code="peripapillary_atrophy",
                summary="Peripapillary atrophy marker contributes to a separate multimodal risk head.",
                observed_value=sidecar.peripapillary_atrophy,
            )
        )
        if sidecar.peripapillary_atrophy == "present":
            points += 1
    if sidecar.posterior_pole_concern != "unknown":
        available += 1
        evidence.append(
            RiskHeadEvidence(
                code="posterior_pole_concern",
                summary="Posterior-pole concern marker contributes to a separate multimodal risk head.",
                observed_value=sidecar.posterior_pole_concern,
            )
        )
        if sidecar.posterior_pole_concern == "present":
            points += 2

    if available == 0:
        tier = "indeterminate"
    elif points >= 2:
        tier = "high"
    elif points >= 1:
        tier = "monitor"
    else:
        tier = "low"

    return RiskHeadOutput(
        head_name="fundus_posterior_segment_risk",
        status=status,
        risk_tier=tier,
        score=_score(min(points, available), available),
        supporting_evidence=tuple(evidence),
        warnings=warnings,
        disclaimer="Rule-based multimodal head for research only; not a causal or clinical claim.",
    )


def build_multimodal_risk_heads(sidecars: MultimodalSidecarBundle) -> MultimodalRiskHeadBundle:
    heads = (
        _choroid_head(sidecars.choroid_cvi),
        _posterior_contour_head(sidecars.posterior_contour),
        _fundus_head(sidecars.fundus_posterior_segment),
    )
    statuses = {item.status for item in heads}
    if statuses == {"not_provided"}:
        overall_status: MultimodalRestrictionStatus = "not_provided"
    elif "blocked" in statuses:
        overall_status = "blocked"
    elif "low_confidence" in statuses:
        overall_status = "low_confidence"
    else:
        overall_status = "supported"
    return MultimodalRiskHeadBundle(
        overall_status=overall_status,
        heads=heads,
        disclaimers=(
            "risk_heads_are_rule_based_and_separate_from_the_core_dynamics",
            "risk_heads_do_not_modify_x_t_L_C_N",
            "risk_heads_are_not_causal_claims_or_clinical_recommendations",
        ),
    )
