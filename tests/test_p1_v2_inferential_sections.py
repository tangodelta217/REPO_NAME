from __future__ import annotations

from pathlib import Path
import re


REPO_ROOT = Path(__file__).resolve().parents[1]


def _read(path: str) -> str:
    text = (REPO_ROOT / path).read_text(encoding="utf-8")
    normalized = re.sub(r"\\texttt\{([^}]+)\}", r"`\1`", text)
    return normalized.lower()


def test_p1_v2_inferential_boundary_tracks_regimes_and_profile_classes() -> None:
    text = _read("papers/paper1/p1_v2/sections/05_inferential_boundary.tex")

    for required in (
        "regimes `a/b/c/d` are not severity labels and not clinical stages",
        "regime `a` lacks direct axial observation",
        "a/b` therefore do not support individualized structural ranking",
        "regime `d` adds informative treatment history and adherence closure",
        "the regime label is a ceiling on possible support, not a guarantee of sharp inference",
        "the correct inferential object is therefore the feasible set",
        "`contracted_point`",
        "`envelope`",
        "`profile_only`",
        "`unsupported`",
        "`supported`, `low_confidence`, or `blocked`",
    ):
        assert required in text


def test_p1_v2_scenario_and_multimodal_section_tracks_boundaries() -> None:
    text = _read("papers/paper1/p1_v2/sections/06_scenarios_multimodal_boundary.tex")

    for required in (
        "model-conditioned rather than causal",
        "`evaluable`",
        "`gray_zone`",
        "`abstain`",
        "counterfactual outputs hold child parameters fixed and change only control histories",
        "`research_only` auxiliary surfaces",
        "they do not parse images",
        "they do not infer fitted core parameters from sidecars",
        "`restriction_hints`",
        "`canonicality_hints`",
        "summarized choroid/oct sidecars and summarized posterior-contour sidecars",
        "rejection of image-like payloads",
        "it does not establish transportability, clinical value, or downstream improvement in individual inference",
    ):
        assert required in text


def test_p1_v2_falsification_program_keeps_non_claim_boundaries() -> None:
    text = _read("papers/paper1/p1_v2/sections/07_falsifiability_limitations.tex")

    for required in (
        "the paper is not offered as a validation report",
        "if repeated canonical `al`-anchored histories in regimes `c/d` fail to contract feasible sets any more than regime `a/b` histories",
        "override `gray_zone` and `abstain` states with point winners",
        "refractive-only orthokeratology histories could routinely identify structural slowing without axial anchoring",
        "if useful multimodal support required image parsing, hidden latent manifolds, or direct sidecar-to-parameter inference",
        "it does not test therapeutic superiority, clinical readiness, universal transportability, or causal treatment effects",
    ):
        assert required in text
