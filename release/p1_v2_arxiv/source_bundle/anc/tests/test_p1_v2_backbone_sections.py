from __future__ import annotations

from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]


def _read(path: str) -> str:
    return (REPO_ROOT / path).read_text(encoding="utf-8").lower()


def test_p1_v2_state_space_section_tracks_units_time_basis_and_mu_law() -> None:
    text = _read("papers/paper1/p1_v2/sections/03_canonical_state_space.tex")

    for required in (
        "deterministic monthly eye-level system",
        "\\delta = 1 \\text{ month}",
        "12 months = 1 year",
        "age $a_t$ is exogenous, expressed in years, and evaluated at the start of each monthly step",
        "the slow excess structural drive remains a derived child-level term",
        "\\mu_t = \\mu_0 \\exp\\big(-\\lambda_\\mu (a_t-a_0)\\big)",
        "keratometry $k_t$ is an exogenous refractive input in diopters",
        "canonical fallback is $k_{ref}$",
        "principal rollout invariant is structural monotonicity",
    ):
        assert required in text


def test_p1_v2_observation_section_tracks_lineage_harmonization_and_washout() -> None:
    text = _read("papers/paper1/p1_v2/sections/04_observation_treatment_semantics.tex")

    for required in (
        "provenance-aware observation",
        "same\\_device\\_same\\_software",
        "mixed\\_device\\_harmonized",
        "mixed\\_device\\_unharmonized",
        "measurement\\_order\\_shift",
        "no offset or calibration correction is invented in this paper",
        "washout-incomplete states",
        "recovered native-eye readings",
        "native\\_eye\\_non\\_recovery",
    ):
        assert required in text


def test_p1_v2_treatment_memory_section_keeps_core_boundaries() -> None:
    text = _read("papers/paper1/p1_v2/sections/04_observation_treatment_semantics.tex")

    for required in (
        "the endogenous memory lives in the canonical state through $c_t$",
        "auxiliary exposure-memory summaries $e_t^{(m)}$",
        "do not enlarge the latent state",
        "ortho-k may leave the structural channel active, the direct optical/corneal channel active, and observational contamination active at the same time",
        "$u_{env}$ remains part of the operating-point control vector but should not be read as a therapy-equivalent channel",
    ):
        assert required in text
