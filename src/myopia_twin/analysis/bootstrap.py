from __future__ import annotations

from dataclasses import dataclass
import random
from statistics import fmean

_RESAMPLING_UNITS = {"eye_series", "patient", "site_cluster"}


@dataclass(frozen=True)
class BootstrapSettings:
    random_seed: int = 0
    replicates: int = 128
    resampling_unit: str = "eye_series"
    preserve_strata: bool = True

    def to_json_dict(self) -> dict[str, object]:
        return {
            "preserve_strata": self.preserve_strata,
            "random_seed": self.random_seed,
            "replicates": self.replicates,
            "resampling_unit": self.resampling_unit,
        }


@dataclass(frozen=True)
class BootstrapObservation:
    metric: str
    analysis_track: str
    patient_id: str
    eye: str
    regime: str
    horizon_months: int
    device_stratum: str
    cycloplegia_stratum: str
    ortho_k_stratum: str
    value: float
    site_cluster_id: str | None = None

    def stratum_key(self) -> tuple[str, str, int, str, str, str]:
        return (
            self.analysis_track,
            self.regime,
            self.horizon_months,
            self.device_stratum,
            self.cycloplegia_stratum,
            self.ortho_k_stratum,
        )

    def resampling_key(self, unit: str) -> str:
        if unit == "eye_series":
            return f"{self.patient_id}:{self.eye}"
        if unit == "patient":
            return self.patient_id
        if unit == "site_cluster":
            if self.site_cluster_id in (None, ""):
                raise ValueError("site_cluster resampling requires site_cluster_id on every observation")
            return self.site_cluster_id
        raise ValueError(f"unsupported resampling unit: {unit}")


@dataclass(frozen=True)
class BootstrapMetricSummary:
    metric: str
    analysis_track: str
    regime: str
    horizon_months: int
    device_stratum: str
    cycloplegia_stratum: str
    ortho_k_stratum: str
    sample_count: int
    replicate_count: int
    observed_mean: float | None
    bootstrap_mean: float | None
    bootstrap_min: float | None
    bootstrap_max: float | None

    def to_row(self) -> dict[str, object]:
        return {
            "analysis_track": self.analysis_track,
            "bootstrap_max": None if self.bootstrap_max is None else round(self.bootstrap_max, 6),
            "bootstrap_mean": None if self.bootstrap_mean is None else round(self.bootstrap_mean, 6),
            "bootstrap_min": None if self.bootstrap_min is None else round(self.bootstrap_min, 6),
            "cycloplegia_stratum": self.cycloplegia_stratum,
            "device_stratum": self.device_stratum,
            "horizon_months": self.horizon_months,
            "metric": self.metric,
            "observed_mean": None if self.observed_mean is None else round(self.observed_mean, 6),
            "ortho_k_stratum": self.ortho_k_stratum,
            "regime": self.regime,
            "replicate_count": self.replicate_count,
            "sample_count": self.sample_count,
        }


def bootstrap_metric_summaries(
    observations: tuple[BootstrapObservation, ...],
    *,
    settings: BootstrapSettings,
) -> tuple[BootstrapMetricSummary, ...]:
    if settings.resampling_unit not in _RESAMPLING_UNITS:
        raise ValueError(
            f"bootstrap_metric_summaries supports only {sorted(_RESAMPLING_UNITS)} resampling units"
        )

    grouped: dict[tuple[str, tuple[str, str, int, str, str, str]], list[BootstrapObservation]] = {}
    for observation in observations:
        grouped.setdefault((observation.metric, observation.stratum_key()), []).append(observation)

    generator = random.Random(settings.random_seed)
    summaries: list[BootstrapMetricSummary] = []
    for (metric, stratum_key), items in sorted(grouped.items()):
        observed_values = [item.value for item in items]
        unit_groups: dict[str, list[float]] = {}
        for item in items:
            unit_groups.setdefault(item.resampling_key(settings.resampling_unit), []).append(item.value)
        ordered_unit_keys = sorted(unit_groups)
        replicate_means: list[float] = []
        for _ in range(settings.replicates):
            sampled_values: list[float] = []
            for _ in range(len(ordered_unit_keys)):
                selected_key = ordered_unit_keys[generator.randrange(len(ordered_unit_keys))]
                sampled_values.extend(unit_groups[selected_key])
            replicate_means.append(fmean(sampled_values))
        analysis_track, regime, horizon_months, device_stratum, cycloplegia_stratum, ortho_k_stratum = stratum_key
        summaries.append(
            BootstrapMetricSummary(
                metric=metric,
                analysis_track=analysis_track,
                regime=regime,
                horizon_months=horizon_months,
                device_stratum=device_stratum,
                cycloplegia_stratum=cycloplegia_stratum,
                ortho_k_stratum=ortho_k_stratum,
                sample_count=len(items),
                replicate_count=settings.replicates,
                observed_mean=fmean(observed_values),
                bootstrap_mean=fmean(replicate_means),
                bootstrap_min=min(replicate_means),
                bootstrap_max=max(replicate_means),
            )
        )
    return tuple(summaries)
