from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from myopia_twin.inference.profile_boxes import FeasibleBoxes, ParameterInterval

MultimodalRestrictionStatus = Literal["not_provided", "supported", "low_confidence", "blocked"]
MultimodalCanonicalityStatus = Literal["unchanged", "review_required", "restricted"]
MultimodalRiskHeadStatus = Literal["not_provided", "supported", "low_confidence", "blocked"]
MultimodalRiskTier = Literal["low", "monitor", "high", "indeterminate"]
SidecarQuality = Literal["usable", "limited", "unusable", "unknown"]
RestrictionParameterName = Literal[
    "mu0_mm_per_month",
    "q_eff_per_month",
    "response_gain_mm_per_month",
]
ChoroidInterpretation = Literal["thin_for_context", "within_expected", "thick_for_context", "unknown"]
CviInterpretation = Literal["low_for_context", "within_expected", "high_for_context", "unknown"]
PosteriorContourClass = Literal["regular", "borderline_irregular", "pathologic_like", "unknown"]
MarkerPresence = Literal["absent", "present", "unknown"]
TessellationClass = Literal["none", "mild", "marked", "unknown"]
ContractionDirection = Literal["unchanged", "narrowed", "emptied", "not_supported"]


def _round_float(value: float | None) -> float | None:
    if value is None:
        return None
    return round(value, 6)


def interval_to_json_dict(interval: ParameterInterval | None) -> dict[str, object] | None:
    if interval is None:
        return None
    return {
        "lower": _round_float(interval.lower),
        "upper": _round_float(interval.upper),
        "width": _round_float(interval.width),
    }


@dataclass(frozen=True)
class ParameterRestrictionHint:
    parameter_name: RestrictionParameterName
    lower: float
    upper: float
    rationale: str
    provenance_label: str

    def __post_init__(self) -> None:
        if self.upper < self.lower:
            raise ValueError("restriction hint upper bound must be greater than or equal to lower bound")

    def as_interval(self) -> ParameterInterval:
        return ParameterInterval(lower=self.lower, upper=self.upper)

    def to_json_dict(self) -> dict[str, object]:
        return {
            "interval": interval_to_json_dict(self.as_interval()),
            "parameter_name": self.parameter_name,
            "provenance_label": self.provenance_label,
            "rationale": self.rationale,
        }


@dataclass(frozen=True)
class ChoroidCviSidecar:
    source_id: str
    acquisition_quality: SidecarQuality
    provenance_complete: bool
    choroid_thickness_um: float | None = None
    cvi: float | None = None
    thickness_interpretation: ChoroidInterpretation = "unknown"
    cvi_interpretation: CviInterpretation = "unknown"
    restriction_hints: tuple[ParameterRestrictionHint, ...] = ()

    def to_json_dict(self) -> dict[str, object]:
        return {
            "acquisition_quality": self.acquisition_quality,
            "choroid_thickness_um": _round_float(self.choroid_thickness_um),
            "cvi": _round_float(self.cvi),
            "cvi_interpretation": self.cvi_interpretation,
            "provenance_complete": self.provenance_complete,
            "restriction_hints": [item.to_json_dict() for item in self.restriction_hints],
            "source_id": self.source_id,
            "thickness_interpretation": self.thickness_interpretation,
        }


@dataclass(frozen=True)
class PosteriorContourSidecar:
    source_id: str
    acquisition_quality: SidecarQuality
    provenance_complete: bool
    contour_class: PosteriorContourClass = "unknown"
    posterior_staphyloma_suspected: MarkerPresence = "unknown"
    restriction_hints: tuple[ParameterRestrictionHint, ...] = ()

    def to_json_dict(self) -> dict[str, object]:
        return {
            "acquisition_quality": self.acquisition_quality,
            "contour_class": self.contour_class,
            "posterior_staphyloma_suspected": self.posterior_staphyloma_suspected,
            "provenance_complete": self.provenance_complete,
            "restriction_hints": [item.to_json_dict() for item in self.restriction_hints],
            "source_id": self.source_id,
        }


@dataclass(frozen=True)
class FundusPosteriorSegmentSidecar:
    source_id: str
    acquisition_quality: SidecarQuality
    provenance_complete: bool
    tessellation_class: TessellationClass = "unknown"
    peripapillary_atrophy: MarkerPresence = "unknown"
    posterior_pole_concern: MarkerPresence = "unknown"
    restriction_hints: tuple[ParameterRestrictionHint, ...] = ()

    def to_json_dict(self) -> dict[str, object]:
        return {
            "acquisition_quality": self.acquisition_quality,
            "peripapillary_atrophy": self.peripapillary_atrophy,
            "posterior_pole_concern": self.posterior_pole_concern,
            "provenance_complete": self.provenance_complete,
            "restriction_hints": [item.to_json_dict() for item in self.restriction_hints],
            "source_id": self.source_id,
            "tessellation_class": self.tessellation_class,
        }


@dataclass(frozen=True)
class MultimodalSidecarBundle:
    choroid_cvi: ChoroidCviSidecar | None = None
    posterior_contour: PosteriorContourSidecar | None = None
    fundus_posterior_segment: FundusPosteriorSegmentSidecar | None = None

    def provided_modalities(self) -> tuple[str, ...]:
        names: list[str] = []
        if self.choroid_cvi is not None:
            names.append("choroid_cvi")
        if self.posterior_contour is not None:
            names.append("posterior_contour")
        if self.fundus_posterior_segment is not None:
            names.append("fundus_posterior_segment")
        return tuple(names)

    def has_any_sidecar(self) -> bool:
        return any(
            item is not None
            for item in (
                self.choroid_cvi,
                self.posterior_contour,
                self.fundus_posterior_segment,
            )
        )

    def to_json_dict(self) -> dict[str, object]:
        return {
            "choroid_cvi": None if self.choroid_cvi is None else self.choroid_cvi.to_json_dict(),
            "fundus_posterior_segment": (
                None
                if self.fundus_posterior_segment is None
                else self.fundus_posterior_segment.to_json_dict()
            ),
            "posterior_contour": (
                None if self.posterior_contour is None else self.posterior_contour.to_json_dict()
            ),
            "provided_modalities": list(self.provided_modalities()),
        }


@dataclass(frozen=True)
class ParameterContractionMetadata:
    parameter_name: RestrictionParameterName
    original_interval: ParameterInterval | None
    hint_interval: ParameterInterval | None
    contracted_interval: ParameterInterval | None
    direction: ContractionDirection
    width_before: float | None
    width_after: float | None

    def to_json_dict(self) -> dict[str, object]:
        return {
            "contracted_interval": interval_to_json_dict(self.contracted_interval),
            "direction": self.direction,
            "hint_interval": interval_to_json_dict(self.hint_interval),
            "original_interval": interval_to_json_dict(self.original_interval),
            "parameter_name": self.parameter_name,
            "width_after": _round_float(self.width_after),
            "width_before": _round_float(self.width_before),
        }


@dataclass(frozen=True)
class FeasibleSetContractionMetadata:
    feasible_set_contracted: bool
    empty_after_restriction: bool
    contracted_parameter_count: int
    applied_hint_count: int
    total_width_before: float | None
    total_width_after: float | None
    parameter_metadata: tuple[ParameterContractionMetadata, ...]

    def to_json_dict(self) -> dict[str, object]:
        return {
            "applied_hint_count": self.applied_hint_count,
            "contracted_parameter_count": self.contracted_parameter_count,
            "empty_after_restriction": self.empty_after_restriction,
            "feasible_set_contracted": self.feasible_set_contracted,
            "parameter_metadata": [item.to_json_dict() for item in self.parameter_metadata],
            "total_width_after": _round_float(self.total_width_after),
            "total_width_before": _round_float(self.total_width_before),
        }


@dataclass(frozen=True)
class RiskHeadEvidence:
    code: str
    summary: str
    observed_value: str | float | None

    def to_json_dict(self) -> dict[str, object]:
        return {
            "code": self.code,
            "observed_value": (
                _round_float(self.observed_value)
                if isinstance(self.observed_value, float)
                else self.observed_value
            ),
            "summary": self.summary,
        }


@dataclass(frozen=True)
class RiskHeadOutput:
    head_name: str
    status: MultimodalRiskHeadStatus
    risk_tier: MultimodalRiskTier
    score: float | None
    supporting_evidence: tuple[RiskHeadEvidence, ...]
    warnings: tuple[str, ...]
    disclaimer: str

    def to_json_dict(self) -> dict[str, object]:
        return {
            "disclaimer": self.disclaimer,
            "head_name": self.head_name,
            "risk_tier": self.risk_tier,
            "score": _round_float(self.score),
            "status": self.status,
            "supporting_evidence": [item.to_json_dict() for item in self.supporting_evidence],
            "warnings": list(self.warnings),
        }


@dataclass(frozen=True)
class MultimodalRiskHeadBundle:
    overall_status: MultimodalRestrictionStatus
    heads: tuple[RiskHeadOutput, ...]
    disclaimers: tuple[str, ...]

    def to_json_dict(self) -> dict[str, object]:
        return {
            "disclaimers": list(self.disclaimers),
            "heads": [item.to_json_dict() for item in self.heads],
            "overall_status": self.overall_status,
        }


@dataclass(frozen=True)
class MultimodalRestrictionResult:
    status: MultimodalRestrictionStatus
    canonicality_status: MultimodalCanonicalityStatus
    original_boxes: FeasibleBoxes | None
    contracted_boxes: FeasibleBoxes | None
    sidecars: MultimodalSidecarBundle
    contraction_metadata: FeasibleSetContractionMetadata
    restriction_reasons: tuple[str, ...]
    provenance_warnings: tuple[str, ...]
    low_confidence_reasons: tuple[str, ...]
    risk_head_outputs: tuple[RiskHeadOutput, ...]
    disclaimers: tuple[str, ...]

    def to_json_dict(self) -> dict[str, object]:
        return {
            "canonicality_status": self.canonicality_status,
            "contracted_boxes": feasible_boxes_to_json_dict(self.contracted_boxes),
            "contraction_metadata": self.contraction_metadata.to_json_dict(),
            "disclaimers": list(self.disclaimers),
            "low_confidence_reasons": list(self.low_confidence_reasons),
            "original_boxes": feasible_boxes_to_json_dict(self.original_boxes),
            "provenance_warnings": list(self.provenance_warnings),
            "restriction_reasons": list(self.restriction_reasons),
            "risk_head_outputs": [item.to_json_dict() for item in self.risk_head_outputs],
            "sidecars": self.sidecars.to_json_dict(),
            "status": self.status,
        }


def feasible_boxes_to_json_dict(boxes: FeasibleBoxes | None) -> dict[str, object] | None:
    if boxes is None:
        return None
    return {
        "contraction_threshold_ratio": _round_float(boxes.contraction_threshold_ratio),
        "min_profile_gap_ratio": _round_float(boxes.min_profile_gap_ratio),
        "mu0_mm_per_month": interval_to_json_dict(boxes.mu0_mm_per_month),
        "mu0_width_ratio": _round_float(boxes.mu0_width_ratio),
        "objective_gap_ratio": _round_float(boxes.objective_gap_ratio),
        "profile_class": boxes.profile_class,
        "q_eff_per_month": interval_to_json_dict(boxes.q_eff_per_month),
        "q_eff_width_ratio": _round_float(boxes.q_eff_width_ratio),
        "response_gain_mm_per_month": interval_to_json_dict(boxes.response_gain_mm_per_month),
        "response_gain_width_ratio": _round_float(boxes.response_gain_width_ratio),
    }
