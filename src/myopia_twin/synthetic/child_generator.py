from __future__ import annotations

from dataclasses import dataclass
from random import Random
from typing import Literal

from myopia_twin.domain.types import EyeLabel
from myopia_twin.model.minimal import ChildParams, PopulationParams, emmetropic_axial_length, non_axial_reference_D
from myopia_twin.population.frozen import FrozenPopulationLayer
from myopia_twin.synthetic.priors import SyntheticDatasetConfig, SyntheticFieldProvenance

SyntheticSex = Literal["female", "male"]


@dataclass(frozen=True)
class SyntheticEyeBaseline:
    eye: EyeLabel
    axial_length_mm_0: float
    non_axial_offset_D_0: float
    keratometry_D_0: float

    def to_json_dict(self) -> dict[str, object]:
        return {
            "axial_length_mm_0": self.axial_length_mm_0,
            "eye": self.eye,
            "keratometry_D_0": self.keratometry_D_0,
            "non_axial_offset_D_0": self.non_axial_offset_D_0,
        }


@dataclass(frozen=True)
class SyntheticChildSpec:
    patient_id: str
    pseudonym: str
    sex: SyntheticSex
    baseline_age_years: float
    parental_myopia_count: int
    ethnicity_bucket: str | None
    child_params: ChildParams
    eye_baselines: tuple[SyntheticEyeBaseline, ...]
    field_provenance: dict[str, SyntheticFieldProvenance]

    def eye_baseline(self, eye: EyeLabel) -> SyntheticEyeBaseline:
        for item in self.eye_baselines:
            if item.eye == eye:
                return item
        raise KeyError(f"unknown eye: {eye}")

    def to_json_dict(self) -> dict[str, object]:
        return {
            "baseline_age_years": self.baseline_age_years,
            "child_params": {
                "age0_years": self.child_params.age0_years,
                "mu0_mm_per_month": self.child_params.mu0_mm_per_month,
                "q_eff_per_month": self.child_params.q_eff_per_month,
                "response_gain_mm_per_month": self.child_params.response_gain_mm_per_month,
            },
            "ethnicity_bucket": self.ethnicity_bucket,
            "eye_baselines": [item.to_json_dict() for item in self.eye_baselines],
            "field_provenance": {
                key: value.to_json_dict() for key, value in self.field_provenance.items()
            },
            "parental_myopia_count": self.parental_myopia_count,
            "patient_id": self.patient_id,
            "pseudonym": self.pseudonym,
            "sex": self.sex,
        }


def _sample_child_params(rng: Random, baseline_age_years: float, layer: FrozenPopulationLayer) -> ChildParams:
    box = layer.child_parameter_box
    return ChildParams(
        mu0_mm_per_month=rng.uniform(box.mu0_min_mm_per_month, box.mu0_max_mm_per_month),
        q_eff_per_month=rng.uniform(box.q_eff_min_per_month, box.q_eff_max_per_month),
        response_gain_mm_per_month=rng.uniform(
            box.response_gain_min_mm_per_month,
            box.response_gain_max_mm_per_month,
        ),
        age0_years=baseline_age_years,
    )


def _sample_eye_baselines(
    rng: Random,
    *,
    baseline_age_years: float,
    child: ChildParams,
    population: PopulationParams,
) -> tuple[SyntheticEyeBaseline, ...]:
    del child
    shared_axial_offset = rng.uniform(0.10, 1.00)
    shared_non_axial_offset = rng.uniform(-0.50, 0.50)
    shared_keratometry = population.reference.keratometry_reference_D + rng.uniform(-0.75, 0.75)
    baselines: list[SyntheticEyeBaseline] = []
    for eye, eye_axial_offset, eye_non_axial_offset, eye_k_offset in (
        ("OD", -0.04, -0.10, -0.08),
        ("OS", 0.04, 0.10, 0.08),
    ):
        keratometry = shared_keratometry + eye_k_offset
        l0 = emmetropic_axial_length(baseline_age_years, population.reference) + shared_axial_offset + eye_axial_offset
        n0 = non_axial_reference_D(baseline_age_years, keratometry, population) + shared_non_axial_offset + eye_non_axial_offset
        baselines.append(
            SyntheticEyeBaseline(
                eye=eye,
                axial_length_mm_0=l0,
                non_axial_offset_D_0=n0,
                keratometry_D_0=keratometry,
            )
        )
    return tuple(baselines)


def generate_child_spec(
    *,
    rng: Random,
    patient_index: int,
    config: SyntheticDatasetConfig,
    layer: FrozenPopulationLayer,
    population: PopulationParams,
    field_provenance: dict[str, SyntheticFieldProvenance],
) -> SyntheticChildSpec:
    baseline_age_years = rng.uniform(config.age_min_years, config.operational_age_upper_bound)
    child = _sample_child_params(rng, baseline_age_years, layer)
    sex: SyntheticSex = "female" if rng.random() < 0.5 else "male"
    ethnicity_bucket = rng.choice((None, "bucket_a", "bucket_b", "bucket_c"))
    patient_id = f"{config.profile_name}-synthetic-{patient_index + 1:04d}"
    pseudonym = f"{config.profile_name[:1].upper()}P-{config.seed:04d}-{patient_index + 1:04d}"
    return SyntheticChildSpec(
        patient_id=patient_id,
        pseudonym=pseudonym,
        sex=sex,
        baseline_age_years=baseline_age_years,
        parental_myopia_count=rng.randrange(0, 3),
        ethnicity_bucket=ethnicity_bucket,
        child_params=child,
        eye_baselines=_sample_eye_baselines(
            rng,
            baseline_age_years=baseline_age_years,
            child=child,
            population=population,
        ),
        field_provenance={
            key: value
            for key, value in field_provenance.items()
            if key in {
                "baseline_age_years",
                "child_params",
                "eye_baseline_biometrics",
                "sex",
            }
        },
    )
