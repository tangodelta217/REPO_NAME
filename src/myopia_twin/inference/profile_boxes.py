from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from myopia_twin.inference.confidence import FitSupport, ProfileDiagnostics
from myopia_twin.model.minimal import ChildParameterBox, ChildParams

ProfileClass = Literal["contracted_point", "envelope", "profile_only", "unsupported"]


@dataclass(frozen=True)
class ParameterInterval:
    lower: float
    upper: float

    @property
    def width(self) -> float:
        return self.upper - self.lower


@dataclass(frozen=True)
class FeasibleBoxes:
    mu0_mm_per_month: ParameterInterval | None
    q_eff_per_month: ParameterInterval | None
    response_gain_mm_per_month: ParameterInterval | None
    profile_class: ProfileClass
    mu0_width_ratio: float | None
    q_eff_width_ratio: float | None
    response_gain_width_ratio: float | None
    contraction_threshold_ratio: float
    min_profile_gap_ratio: float
    objective_gap_ratio: float


def _interval(values: tuple[float, ...]) -> ParameterInterval | None:
    if not values:
        return None
    return ParameterInterval(lower=min(values), upper=max(values))


def _width_ratio(
    interval: ParameterInterval | None,
    *,
    lower: float,
    upper: float,
) -> float | None:
    if interval is None:
        return None
    support_span = max(upper - lower, 1e-12)
    return interval.width / support_span


def _profile_gap_supported(gap_ratio: float | None, minimum_gap_ratio: float) -> bool:
    if gap_ratio is None:
        return True
    return gap_ratio >= minimum_gap_ratio


def _point_supported(
    *,
    support: FitSupport,
    mu0_width_ratio: float | None,
    q_eff_width_ratio: float | None,
    response_gain_width_ratio: float | None,
    diagnostics: ProfileDiagnostics,
    contraction_threshold_ratio: float,
    min_profile_gap_ratio: float,
) -> bool:
    if mu0_width_ratio is None or mu0_width_ratio > contraction_threshold_ratio:
        return False
    if not support.q_eff_supported:
        return False
    if q_eff_width_ratio is None or q_eff_width_ratio > contraction_threshold_ratio:
        return False
    if not _profile_gap_supported(diagnostics.q_eff_profile_gap_ratio, min_profile_gap_ratio):
        return False
    if support.regime == "C":
        return True
    if not support.xi_supported:
        return False
    if response_gain_width_ratio is None or response_gain_width_ratio > contraction_threshold_ratio:
        return False
    return _profile_gap_supported(
        diagnostics.response_gain_profile_gap_ratio,
        min_profile_gap_ratio,
    )


def build_feasible_boxes(
    *,
    admissible_children: tuple[ChildParams, ...],
    support: FitSupport,
    box: ChildParameterBox,
    profile_diagnostics: ProfileDiagnostics,
    objective_gap_ratio: float,
    contraction_threshold_ratio: float = 0.25,
    min_profile_gap_ratio: float = 0.001,
) -> FeasibleBoxes:
    if not admissible_children:
        return FeasibleBoxes(
            mu0_mm_per_month=None,
            q_eff_per_month=None,
            response_gain_mm_per_month=None,
            profile_class="unsupported",
            mu0_width_ratio=None,
            q_eff_width_ratio=None,
            response_gain_width_ratio=None,
            contraction_threshold_ratio=contraction_threshold_ratio,
            min_profile_gap_ratio=min_profile_gap_ratio,
            objective_gap_ratio=objective_gap_ratio,
        )

    mu0_interval = _interval(tuple(item.mu0_mm_per_month for item in admissible_children))
    q_eff_interval = (
        _interval(tuple(item.q_eff_per_month for item in admissible_children))
        if support.q_eff_supported
        else None
    )
    response_gain_interval = (
        _interval(tuple(item.response_gain_mm_per_month for item in admissible_children))
        if support.xi_supported
        else None
    )
    mu0_width_ratio = _width_ratio(
        mu0_interval,
        lower=box.mu0_min_mm_per_month,
        upper=box.mu0_max_mm_per_month,
    )
    q_eff_width_ratio = (
        _width_ratio(
            q_eff_interval,
            lower=box.q_eff_min_per_month,
            upper=box.q_eff_max_per_month,
        )
        if support.q_eff_supported
        else None
    )
    response_gain_width_ratio = (
        _width_ratio(
            response_gain_interval,
            lower=box.response_gain_min_mm_per_month,
            upper=box.response_gain_max_mm_per_month,
        )
        if support.xi_supported
        else None
    )

    if _point_supported(
        support=support,
        mu0_width_ratio=mu0_width_ratio,
        q_eff_width_ratio=q_eff_width_ratio,
        response_gain_width_ratio=response_gain_width_ratio,
        diagnostics=profile_diagnostics,
        contraction_threshold_ratio=contraction_threshold_ratio,
        min_profile_gap_ratio=min_profile_gap_ratio,
    ):
        profile_class: ProfileClass = "contracted_point"
    elif not support.q_eff_supported or (support.regime == "D" and not support.xi_supported):
        profile_class = "profile_only"
    else:
        profile_class = "envelope"

    return FeasibleBoxes(
        mu0_mm_per_month=mu0_interval,
        q_eff_per_month=q_eff_interval,
        response_gain_mm_per_month=response_gain_interval,
        profile_class=profile_class,
        mu0_width_ratio=mu0_width_ratio,
        q_eff_width_ratio=q_eff_width_ratio,
        response_gain_width_ratio=response_gain_width_ratio,
        contraction_threshold_ratio=contraction_threshold_ratio,
        min_profile_gap_ratio=min_profile_gap_ratio,
        objective_gap_ratio=objective_gap_ratio,
    )
