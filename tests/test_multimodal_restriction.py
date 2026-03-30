from myopia_twin.inference.profile_boxes import FeasibleBoxes, ParameterInterval
from myopia_twin.multimodal import (
    ChoroidCviSidecar,
    FundusPosteriorSegmentSidecar,
    MultimodalSidecarBundle,
    ParameterRestrictionHint,
    PosteriorContourSidecar,
    apply_multimodal_restrictions,
    build_multimodal_risk_heads,
)


def _base_boxes() -> FeasibleBoxes:
    return FeasibleBoxes(
        mu0_mm_per_month=ParameterInterval(lower=0.01, upper=0.04),
        q_eff_per_month=ParameterInterval(lower=0.10, upper=0.50),
        response_gain_mm_per_month=ParameterInterval(lower=0.00, upper=0.02),
        profile_class="envelope",
        mu0_width_ratio=0.666667,
        q_eff_width_ratio=0.689655,
        response_gain_width_ratio=0.666667,
        contraction_threshold_ratio=0.25,
        min_profile_gap_ratio=0.001,
        objective_gap_ratio=0.05,
    )


def test_multimodal_restriction_contracts_feasible_boxes_from_explicit_hints() -> None:
    sidecars = MultimodalSidecarBundle(
        choroid_cvi=ChoroidCviSidecar(
            source_id="oct-001",
            acquisition_quality="usable",
            provenance_complete=True,
            choroid_thickness_um=215.0,
            cvi=0.56,
            thickness_interpretation="thin_for_context",
            cvi_interpretation="low_for_context",
            restriction_hints=(
                ParameterRestrictionHint(
                    parameter_name="mu0_mm_per_month",
                    lower=0.02,
                    upper=0.03,
                    rationale="Thin-for-context choroid supports excluding the lowest structural-drive region.",
                    provenance_label="oct_summary_v1",
                ),
                ParameterRestrictionHint(
                    parameter_name="q_eff_per_month",
                    lower=0.20,
                    upper=0.40,
                    rationale="Choroid/CVI sidecar supports a narrower feedback-gain envelope only as a restriction hint.",
                    provenance_label="oct_summary_v1",
                ),
            ),
        )
    )

    result = apply_multimodal_restrictions(_base_boxes(), sidecars)

    assert result.status == "supported"
    assert result.canonicality_status == "unchanged"
    assert result.contracted_boxes is not None
    assert result.contracted_boxes.mu0_mm_per_month == ParameterInterval(0.02, 0.03)
    assert result.contracted_boxes.q_eff_per_month == ParameterInterval(0.20, 0.40)
    assert result.contraction_metadata.feasible_set_contracted
    assert result.contraction_metadata.contracted_parameter_count == 2
    assert any(item.head_name == "choroid_cvi_risk" for item in result.risk_head_outputs)


def test_multimodal_restriction_blocks_when_hint_conflicts_with_feasible_box() -> None:
    sidecars = MultimodalSidecarBundle(
        posterior_contour=PosteriorContourSidecar(
            source_id="contour-001",
            acquisition_quality="usable",
            provenance_complete=True,
            contour_class="regular",
            posterior_staphyloma_suspected="absent",
            restriction_hints=(
                ParameterRestrictionHint(
                    parameter_name="q_eff_per_month",
                    lower=0.60,
                    upper=0.80,
                    rationale="Deliberately conflicting hint for test coverage.",
                    provenance_label="synthetic_conflict",
                ),
            ),
        )
    )

    result = apply_multimodal_restrictions(_base_boxes(), sidecars)

    assert result.status == "blocked"
    assert result.contracted_boxes is None
    assert result.contraction_metadata.empty_after_restriction
    assert "multimodal_hint_conflict" in result.low_confidence_reasons
    assert any(
        reason == "multimodal_hint_conflicts_with_feasible_box_q_eff_per_month"
        for reason in result.restriction_reasons
    )


def test_multimodal_canonicality_can_be_restricted_without_changing_core_dynamics() -> None:
    sidecars = MultimodalSidecarBundle(
        posterior_contour=PosteriorContourSidecar(
            source_id="contour-002",
            acquisition_quality="usable",
            provenance_complete=True,
            contour_class="pathologic_like",
            posterior_staphyloma_suspected="present",
        ),
        fundus_posterior_segment=FundusPosteriorSegmentSidecar(
            source_id="fundus-002",
            acquisition_quality="usable",
            provenance_complete=True,
            tessellation_class="marked",
            peripapillary_atrophy="present",
            posterior_pole_concern="present",
        ),
    )

    result = apply_multimodal_restrictions(_base_boxes(), sidecars)

    assert result.status == "supported"
    assert result.canonicality_status == "restricted"
    assert "posterior_contour_requires_structural_claim_review" in result.restriction_reasons
    assert "fundus_posterior_pole_concern_restricts_primary_claims" in result.restriction_reasons
    assert result.contracted_boxes == _base_boxes()


def test_multimodal_risk_heads_are_optional_and_noncausal() -> None:
    sidecars = MultimodalSidecarBundle(
        choroid_cvi=ChoroidCviSidecar(
            source_id="oct-003",
            acquisition_quality="limited",
            provenance_complete=False,
            thickness_interpretation="thin_for_context",
            cvi_interpretation="low_for_context",
        ),
        fundus_posterior_segment=FundusPosteriorSegmentSidecar(
            source_id="fundus-003",
            acquisition_quality="usable",
            provenance_complete=True,
            tessellation_class="marked",
            peripapillary_atrophy="present",
            posterior_pole_concern="present",
        ),
    )

    heads = build_multimodal_risk_heads(sidecars)

    assert heads.overall_status == "low_confidence"
    assert any(
        "not a causal or clinical claim" in item.disclaimer
        for item in heads.heads
    )
    fundus_head = next(item for item in heads.heads if item.head_name == "fundus_posterior_segment_risk")
    assert fundus_head.risk_tier == "high"
    choroid_head = next(item for item in heads.heads if item.head_name == "choroid_cvi_risk")
    assert choroid_head.status == "low_confidence"
    assert "provenance_incomplete" in choroid_head.warnings
