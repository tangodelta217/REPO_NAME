# Cross-Paper Terminology

## Purpose

Shared terminology guardrail for `Paper 1` and `Paper 2`.

Use this file to keep wording aligned across:

- `papers/paper1/`
- `papers/paper2/`
- `papers/common/`

This document is editorial only.
It does not change canon, claims boundary, or release semantics.

## Shared glossary

| term | authorized definition | where appears | wording to avoid |
|---|---|---|---|
| `AL` / axial length | Primary structural endpoint of the project and of both papers when outcomes are named. | P1 canon and manuscript core; P2 reporting layer and manuscript reporting. | Treating `SE` as structurally interchangeable with `AL`; calling `AL` a secondary output. |
| `SE` / spherical equivalent | Required secondary clinical output; clinically important but not structurally equivalent to `AL` in all contexts. | P1 state/output semantics; P2 frozen forecast reporting. | Calling `SE` the primary structural endpoint; implying refractive change is always structural change. |
| deterministic digital twin | Deterministic, auditable, interpretable modeling framework used by the repo. | P1 as foundational scientific object; P2 as release-backed empirical evaluation context. | `black-box predictor`; `stochastic clinical engine`; language implying hidden process-noise core. |
| `x_t = [L_t, C_t, N_t]^T` | Canonical v1 eye-level state used for scientific claims. | P1 canonical state-space sections and figures. P2 may inherit but must not redefine it. | New latent states; legacy four-state framing as canonical; vague references to an unspecified latent state vector. |
| `mu_t` | Slow parametric excess-growth drive used in P1 as a design choice rather than a free latent state. | P1 manuscript, abstract, figures, source maps. P2 may inherit but should not reinterpret. | `hidden disease state`; `estimated causal driver`; wording that turns `mu_t` into an observed physiological quantity. |
| frozen population layer / operating point | Versioned operating point for reproducible simulation and constrained inference; not an external clinical norm. | P1 canonical population-layer sections, captions, source maps. P2 may inherit the canon but should not promote any empirical output into a normative layer. | `population norm`; `clinical norm`; `validated normative atlas`; wording that makes the operating point universal. |
| `beta_C` | Relative, adimensional structural treatment signature inside the frozen operating point; not absolute clinical efficacy. | P1 manuscript, abstract, captions, source maps. P2 must not reinterpret ranking outputs as a proxy for `beta_C` efficacy. | `absolute efficacy`; `treatment effect size`; wording that pushes child-level magnitude back into `beta_C`. |
| `beta_N` | Direct optical/corneal pathway reserved for orthokeratology; not a structural efficacy term. | P1 manuscript, abstract, captions, source maps. P2 must not use replay or ranking language that erases this distinction. | `structural slowing coefficient`; wording that equates ortho-k refractive change with structural benefit by default. |
| `Regime A/B/C/D` | Inference boundary in P1; levels of admissible interpretation under different data conditions, not a validation hierarchy. | P1 manuscript and supporting pack. P2 may report by regime but should not redefine the regime policy. | `validation ladder`; `maturity ladder`; wording that implies all regimes are clinically validated. |
| model-conditioned | Output is conditioned on the explicit model, frozen assumptions, and declared conditioning elements; not identified causally. | P1 counterfactual sections; P2 replay and ranking sections. | `causal`; `treatment effect`; `effect estimate`; `true response under intervention`. |
| counterfactual | In P1, an auditable scenario under altered control trajectories within the model. In P2, ranking-related comparisons remain tied to replay-qualified, model-conditioned outputs, and standalone `counterfactual ranking` wording should be avoided when simpler `model-conditioned ranking` wording is available. | P1 counterfactual semantics; P2 replay/ranking discussion. | `causal intervention effect`; `what would truly have happened`; `definitive treatment response`; unqualified `counterfactual ranking`. |
| treatment provenance | Explicit episode-level treatment metadata required to decide replay eligibility and interpretability. | P2 manuscript, figures, source maps, reviewer seed. | `causal adjustment layer`; `confounding solution`; wording that implies provenance reconstruction removes bias. |
| observed-treatment replay | Deterministic replay of the observed treatment path between training and evaluation cuts under the current runtime; a consistency audit under observational support. | P2 manuscript, abstract, figures, source maps. | `causal replay`; `quasi-experimental replay`; `treatment-effect estimation`. |
| ranking stability | Replay-qualified, model-conditioned evidence layer with explicit block reasons and caveats; not therapeutic superiority. | P2 manuscript, abstract, figures, source maps, reviewer seed. | `best treatment`; `treatment ranking proof`; `comparative efficacy result`; `clinically settled ranking`. |
| governance states | Explicit visible states such as `evaluable`, `blocked`, `empty`, `not-run`, and `insufficient-evidence`. | P2 release-backed reporting and manuscript package. | Binary success/failure rewriting; language implying blocked means poor performance rather than unsupported interpretation. |
| research-only | Manuscript boundary indicating non-clinical, non-care-facing, non-readiness framing. | P2 core framing; compatible non-claim language in P1. | `validated for care`; `ready for clinics`; `deployment-ready`. |
| clinical validation / readiness | Terms that remain outside the claim surface of both papers. | Mentioned only as non-claims or prohibited claims. | Any affirmative use unless explicitly saying the paper does not claim it. |
| transportability / generalizability | External use beyond the frozen evidence base; not established by P1 or P2 in their current form. | P1 limitations; P2 limitations and applicability boundary. | Default claims of external validity, routine-care generalization, or site-agnostic performance. |

## Editorial use rules

- If a term is defined canonically in `Paper 1`, `Paper 2` may inherit it but should not strengthen or reinterpret it.
- If `Paper 2` uses a stronger term than `Paper 1` would allow, rewrite `Paper 2`.
- When in doubt, prefer `model-conditioned`, `research-only`, `release-backed`, `operating point`, and `bounded evidence layer`.
- Use prohibited terms only in negative form, for example: `does not claim clinical validation`.
