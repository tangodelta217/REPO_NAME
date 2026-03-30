from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

SyntheticStatementClass = Literal[
    "evidence_backed",
    "design_choice",
    "synthetic_assumption",
]
SyntheticProfileName = Literal["demo", "benchmark", "happy_path_demo"]
SyntheticRegime = Literal["A", "B", "C", "D"]


@dataclass(frozen=True)
class SyntheticFieldProvenance:
    field_name: str
    statement_class: SyntheticStatementClass
    rationale: str
    source_refs: tuple[str, ...]

    def to_json_dict(self) -> dict[str, object]:
        return {
            "field_name": self.field_name,
            "rationale": self.rationale,
            "source_refs": list(self.source_refs),
            "statement_class": self.statement_class,
        }


@dataclass(frozen=True)
class SyntheticDatasetConfig:
    profile_name: SyntheticProfileName
    cohort_size: int
    seed: int
    total_months: int = 36
    beta_c_library_key: str = "class_agnostic_default"
    age_min_years: float = 6.0
    age_max_years: float = 15.0
    include_sidecars: bool = True
    include_choroid_oct_placeholders: bool = True
    mixed_device_rate: float = 0.30
    mixed_unharmonized_rate: float = 0.10
    noncanonical_refraction_rate: float = 0.15
    software_change_rate: float = 0.12
    partial_cycloplegia_rate: float = 0.10
    same_device_rate: float = 0.60
    regime_mix: tuple[tuple[SyntheticRegime, float], ...] = (
        ("A", 0.20),
        ("B", 0.20),
        ("C", 0.30),
        ("D", 0.30),
    )
    forced_regime_sequence: tuple[SyntheticRegime, ...] = ()
    forced_scenarios: tuple[str, ...] = ()

    @property
    def operational_age_upper_bound(self) -> float:
        return min(self.age_max_years, 15.0 - self.total_months / 12.0)


def field_provenance_catalog_v1() -> dict[str, SyntheticFieldProvenance]:
    refs = {
        "canon": (
            "spec/MATH_MODEL_v2.md",
            "spec/INFERENCE_SPEC_v2.md",
            "spec/POPULATION_LAYER_v1.md",
        ),
        "observation": (
            "docs/implementation/OBSERVATION_OPERATOR_SPEC.md",
            "docs/clinical/ORTHO_K_WASHOUT_POLICY_v1.md",
        ),
    }
    entries = (
        SyntheticFieldProvenance(
            field_name="baseline_age_years",
            statement_class="evidence_backed",
            rationale="The operational age window follows the frozen v1 population layer domain.",
            source_refs=refs["canon"],
        ),
        SyntheticFieldProvenance(
            field_name="sex",
            statement_class="synthetic_assumption",
            rationale="Sex labels are pseudonymized synthetic descriptors for software evaluation only.",
            source_refs=("docs/data/SYNTHETIC_GENERATION_ASSUMPTIONS.md",),
        ),
        SyntheticFieldProvenance(
            field_name="child_params",
            statement_class="synthetic_assumption",
            rationale="Child-level parameters are sampled from the frozen admissible box and never treated as clinical truth.",
            source_refs=refs["canon"],
        ),
        SyntheticFieldProvenance(
            field_name="eye_baseline_biometrics",
            statement_class="synthetic_assumption",
            rationale="Eye-specific baselines are sampled around the frozen operating point to create auditable synthetic heterogeneity.",
            source_refs=("docs/data/SYNTHETIC_GENERATION_ASSUMPTIONS.md",),
        ),
        SyntheticFieldProvenance(
            field_name="latent_monthly_state",
            statement_class="design_choice",
            rationale="Monthly latent rollouts use the accepted deterministic three-state core without free process noise.",
            source_refs=refs["canon"],
        ),
        SyntheticFieldProvenance(
            field_name="observed_visit_values",
            statement_class="design_choice",
            rationale="Observed channels are generated through the provenance-aware observation operator rather than direct state dumps.",
            source_refs=refs["observation"],
        ),
        SyntheticFieldProvenance(
            field_name="treatment_path",
            statement_class="synthetic_assumption",
            rationale="Treatment paths are synthetic scenarios designed to cover switching, discontinuation, interruptions, and ortho-k edge cases.",
            source_refs=("docs/data/SYNTHETIC_GENERATION_ASSUMPTIONS.md",),
        ),
        SyntheticFieldProvenance(
            field_name="environment_exposure",
            statement_class="design_choice",
            rationale="u_ENV is kept as contextual exposure, not therapy-equivalent treatment.",
            source_refs=("docs/implementation/CONTROL_AND_EXPOSURE_POLICY.md",),
        ),
        SyntheticFieldProvenance(
            field_name="regime_assignment",
            statement_class="design_choice",
            rationale="Synthetic cohorts intentionally mix A/B/C/D observational envelopes to exercise abstention and fitter behavior.",
            source_refs=("spec/INFERENCE_SPEC_v1.md", "spec/INFERENCE_SPEC_v2.md"),
        ),
        SyntheticFieldProvenance(
            field_name="device_and_session_metadata",
            statement_class="design_choice",
            rationale="Observation provenance includes same-device and mixed-device cases for auditability and stress testing.",
            source_refs=refs["observation"],
        ),
        SyntheticFieldProvenance(
            field_name="ortho_k_washout_policy",
            statement_class="design_choice",
            rationale="Washout and stabilization are repo-versioned operational policies, not universal clinical truth.",
            source_refs=("docs/clinical/ORTHO_K_WASHOUT_POLICY_v1.md",),
        ),
        SyntheticFieldProvenance(
            field_name="sidecar_constraints",
            statement_class="design_choice",
            rationale="AL/CR and OCT placeholders are exported as optional restriction sidecars and never enter the latent dynamics.",
            source_refs=("docs/data/SYNTHETIC_DATASET_v1.md",),
        ),
    )
    return {item.field_name: item for item in entries}


def demo_dataset_config(seed: int = 101) -> SyntheticDatasetConfig:
    return SyntheticDatasetConfig(
        profile_name="demo",
        cohort_size=6,
        seed=seed,
        forced_regime_sequence=("A", "B", "C", "D", "C", "D"),
        forced_scenarios=(
            "observation_only",
            "stable_spectacles",
            "switch_atropine_to_soft_cl",
            "ortho_k_recent_washout",
            "stabilized_post_ortho_k",
            "cessation_stress_test",
        ),
    )


def benchmark_dataset_config(seed: int = 202) -> SyntheticDatasetConfig:
    return SyntheticDatasetConfig(
        profile_name="benchmark",
        cohort_size=24,
        seed=seed,
        regime_mix=(
            ("A", 0.17),
            ("B", 0.17),
            ("C", 0.33),
            ("D", 0.33),
        ),
    )


def happy_path_demo_dataset_config(seed: int = 303) -> SyntheticDatasetConfig:
    return SyntheticDatasetConfig(
        profile_name="happy_path_demo",
        cohort_size=4,
        seed=seed,
        same_device_rate=1.0,
        mixed_device_rate=0.0,
        mixed_unharmonized_rate=0.0,
        noncanonical_refraction_rate=0.0,
        software_change_rate=0.0,
        partial_cycloplegia_rate=0.0,
        forced_regime_sequence=("C", "C", "D", "D"),
        forced_scenarios=(
            "stable_atropine",
            "stable_spectacles",
            "stable_soft_cl",
            "switch_atropine_to_soft_cl",
        ),
    )
