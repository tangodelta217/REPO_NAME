# Cross-Paper Boundary Check

## Purpose

Internal consistency check between `Paper 1` and `Paper 2`.

This file verifies that:

- `Paper 1` does not promise more than `Paper 2` can sustain;
- `Paper 2` does not use stronger language than `Paper 1` allows;
- shared boundary terms retain the same meaning across both paper stacks.

Reviewed files for this pass:

- `papers/paper1/manuscript/P1_MASTER.md`
- `papers/paper1/manuscript/P1_ABSTRACT.md`
- `papers/paper1/manuscript/P1_COVER_LETTER.md`
- `papers/paper1/figures/P1_CAPTIONS.md`
- `papers/paper2/manuscript/P2_MASTER.md`
- `papers/paper2/manuscript/P2_ABSTRACT.md`
- `papers/paper2/manuscript/P2_COVER_LETTER.md`
- `papers/paper2/figures/P2_CAPTIONS.md`

## Verdict legend

- `OK`: aligned; no editorial patch required.
- `patch needed`: real inconsistency detected; apply minimal editorial correction.

## Checklist

| item | Paper 1 requirement | Paper 2 requirement | tension detected | verdict |
|---|---|---|---|---|
| Scope identity | Foundational, theoretical, scientific specification paper. | Empirical, release-backed, research-only paper. | None. Scope separation is explicit and stable. | `OK` |
| `AL` primary / `SE` secondary | `AL` primary structural endpoint; `SE` required secondary clinical output. | Reporting layer preserves `AL` primary and `SE` secondary. | None. P2 inherits without strengthening. | `OK` |
| Deterministic core | Deterministic digital twin is the scientific object. | Empirical package is evaluated against the deterministic runtime and frozen release. | None. P2 does not reframe the model as probabilistic or black-box. | `OK` |
| model-conditioned semantics | Counterfactuals are explicitly model-conditioned and not causal. | Replay and ranking are explicitly model-conditioned and not causal. | None. Same semantic boundary is preserved. | `OK` |
| Causality absent | No causal treatment-effect claims. | No causal replay, ranking, or treatment-effect claims. | None. Causal language appears only as a non-claim. | `OK` |
| Clinical readiness absent | No readiness or clinical-deployment claim. | No readiness, care validation, or deployment claim. | None. P2 does not use stronger readiness language than P1 allows. | `OK` |
| External generalization absent | No transportability or external validation claim by default. | No external transportability or routine-care generalization by default. | Minor terminology variant only: `transportability` and `generalizability` are both used as non-claims. | `OK` |
| `Regime A/B/C/D` boundary | Regimes are an inference boundary, not a validation hierarchy. | P2 may report by regime but does not redefine regime semantics. | None. P2 uses regime as reporting stratum only. | `OK` |
| `mu_t` semantics | Slow parametric drive; design choice, not free latent physiology. | P2 does not redefine or operationally reinterpret `mu_t`. | None. P2 remains silent where it should remain silent. | `OK` |
| frozen operating point | Population layer is a frozen operating point, not an external norm. | P2 does not turn empirical results into a normative population claim. | None. No normative promotion detected. | `OK` |
| `beta_C` semantics | Relative, adimensional structural signature; not absolute efficacy. | P2 does not reinterpret ranking or replay outputs as a proxy for absolute efficacy. | None. Ranking language stays bounded. | `OK` |
| `beta_N` semantics | Direct optical/corneal ortho-k channel; not structural efficacy by default. | P2 does not erase the structural-versus-optical distinction in replay or ranking text. | None. No contradiction detected. | `OK` |
| Truth hierarchy | Evidence established, working hypothesis, design decision, and speculation remain explicit. | Same four-layer hierarchy remains explicit in supporting materials and manuscript framing. | None. P2 mirrors the hierarchy without upgrading claims. | `OK` |
| Counterfactual wording discipline | P1 reserves explicit counterfactual semantics for model-conditioned scenario analysis. | P2 may compare replay-qualified ranking outputs, but should avoid stronger standalone `counterfactual ranking` wording when `model-conditioned ranking` is sufficient. | Minor wording ambiguity detected in P2 manuscript; patched minimally to keep cross-paper semantics cleaner. | `OK` |
| Therapeutic ranking language | P1 forbids definitive therapeutic ranking and absolute efficacy claims. | P2 presents ranking stability as bounded, replay-qualified, and non-definitive. | Minor terminology variant only: `therapeutic ranking`, `therapeutic superiority`, and `best treatment` appear only as prohibited language. | `OK` |
| Validation language | P1 rejects clinical validation framing. | P2 rejects clinical validation-for-care framing. | Minor terminology variant only: `clinical validation`, `validation for care`, and `validated for care` are used only in negative form. | `OK` |

## Detected tensions

### Tension 1: validation wording variants

- Observed variants: `clinical validation`, `validation for care`, `validated for care`.
- Assessment: editorial variant only; the semantic boundary is consistent because all variants appear as prohibited or negative-form language.
- Action: no patch needed.

### Tension 2: external-use wording variants

- Observed variants: `transportability`, `generalizability`, `external generalization`.
- Assessment: editorial variant only; all variants are used to mark absence of support beyond the current evidence base.
- Action: no patch needed.

### Tension 3: ranking non-claim wording variants

- Observed variants: `therapeutic ranking`, `therapeutic superiority`, `best treatment`, `comparative efficacy`.
- Assessment: editorial variant only; all variants are prohibited or explicitly negated.
- Action: no patch needed.

### Tension 4: counterfactual wording in Paper 2 ranking text

- Observed variant: `counterfactual ranking` wording used inside the P2 replay/ranking description.
- Assessment: the phrase was not causal, but it was stronger than necessary and less cleanly aligned with the narrower P2 replay vocabulary.
- Action: minimal patch applied in `papers/paper2/manuscript/P2_MASTER.md` to prefer `model-conditioned ranking` wording in the introduction and replay/ranking sections.

## Patch decision

One minor cross-paper wording ambiguity was detected and patched minimally in the current paperization layer.

The authorized action for this pass is:

- create shared harmonization artifacts in `papers/common/`;
- keep `Paper 1` text unchanged and patch `Paper 2` only where wording is unnecessarily stronger than the shared boundary requires;
- use this checklist for future drift control.
