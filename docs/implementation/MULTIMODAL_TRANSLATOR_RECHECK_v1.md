# Multimodal Translator Recheck v1

## Purpose

Re-check, with current repo evidence, whether it is scientifically and product-wise correct to open the optional `raw_sidecar -> restriction_hints` translator now, or whether the higher-return next step is still residual traceability / provenance / pilot closure work.

This note is governance and prioritization only.
It does not implement a raw translator.
It does not change the core dynamic model.
It does not invent mappings from raw OCT / fundus / contour data into core parameters.

## Evidence Established

- The current multimodal layer already has a bounded research-only role:
  - contract feasible sets only from explicit `restriction_hints`;
  - raise canonicality restrictions;
  - emit separate non-causal risk heads.
- The current repo already gets real value from multimodal sidecars without any raw translator:
  - auditable sidecar attachment;
  - explicit-hint contraction;
  - posterior-claim restriction;
  - optional risk heads.
- The release posture no longer records repo-level `P0` blockers, so optional research layers are not blocked by repo-level release posture alone.
- That repo-level green light is narrower than a scientific green light:
  - `COU_PILOT_DATA_INGESTION` remains `partial`;
  - `COU_INDIVIDUAL_RESEARCH_REPORT` remains `partial`;
  - both still require human review.
- Prior provenance is materially improved and machine-readable:
  - `tests/test_prior_traceability.py` verifies scientific-leaf coverage and required fields;
  - `src/myopia_twin/governance/prior_traceability.py` loads the freeze manifest as runtime governance data.
- Prior provenance is still recorded by the repo itself as residual debt:
  - `release_posture_status_v1.json` keeps `B04` at `P2` with status `partially_closed_residual_packaging_gap`;
  - the stated reason is that provenance is machine-readable and runtime-loadable, but not yet packaged as a dedicated release-facing provenance bundle surface.
- Device harmonization policy is hard and already enforced:
  - `mixed_device_without_harmonization` is a `data_quality_blocker`;
  - `mixed_unharmonized` blocks canonical model-conditioned use.
- Device harmonization readiness is not the same thing as site qualification closure:
  - the SOP exists;
  - the site-initiation checklist is still a checklist template;
  - the pilot study protocol still has local placeholders to complete before site opening.
- Pilot/QC closure is baseline-complete, not site-ready complete:
  - the release posture says `pilot_qc_closure_status = baseline_complete`;
  - the context-of-use registry still keeps pilot ingestion as `partial`;
  - the threshold unlock matrix keeps fit-dependent pilot evidence blocked pending a real adjudicated canonical freeze.

## Working Hypothesis

- A raw translator would add some real product value now:
  - reduce manual authoring of `restriction_hints`;
  - centralize raw-sidecar normalization and acquisition QA;
  - provide one staging surface before the current explicit-hint restriction engine.
- A raw translator would add only limited scientific value now:
  - it would standardize preprocessing;
  - it would not, by itself, make the sidecar-to-parameter relation cleaner, better calibrated, or more transportable.
- If opened too early, the translator would mostly convert raw modality summaries into parameter-space hints under still-incomplete traceability and still-preparatory pilot/site closure.

## Design Decision

- Final decision for this prompt: `defer_until_traceability`.
- The raw translator is not repo-level release-blocked.
- It is also not the best next scientific or product priority.
- The higher-return next step is to harden prior numeric traceability and adjacent release-facing provenance closure before opening a raw-to-hint surface that would depend on those same frozen terms.

## Decision Matrix

| Criterion | Repo evidence now | Status | Priority implication |
|---|---|---|---|
| Repo-level optional research layers unblocked | `remaining_p0_count = 0`; optional research gate says proceed if local preconditions hold | pass | Allows future translator work, but does not force it now |
| Existing multimodal restriction layer already useful without translator | explicit `restriction_hints`, canonicality restriction, risk heads, tests in place | pass | Translator is additive convenience, not an unlock for current multimodal value |
| Strong numeric traceability for frozen priors / terms | machine-readable and leaf-covered, but `B04` still open as residual packaging gap; provenance is mostly document-level `design_source`, not a stronger release-facing line-by-line bundle | partial | Favors doing traceability hardening first |
| Hard site/device harmonization policy | SOP and runtime blockers exist | pass | Translator is not needed to close harmonization policy |
| Site/device qualification closure | site-initiation workflow is still template-level and pilot COU remains `partial` with human review | partial | Favors pilot/site closure before raw translator |
| Site-ready pilot package and adjudicated freeze | still not closed; threshold-unlock matrix stays blocked pending real canonical pilot freeze | not_pass | Strong reason to defer translator |

## Explicit Answers

### 1. What new value would a raw translator add today?

Today it would mainly add:

- product value: a single normalization surface that converts raw multimodal sidecars into the already-supported `restriction_hints` contract;
- operational value: less manual hint curation and earlier provenance / quality rejection for raw OCT, fundus, contour, or similar sidecars;
- research convenience: a cleaner handoff from raw-sidecar summaries into the existing restriction engine.

What it would **not** add today:

- new justified claims about `mu0`, `q_eff`, or `response_gain_mm_per_month`;
- calibration of raw-sidecar transport across sites or devices;
- any unlock of currently blocked pilot or Paper 2 evidence gates.

### 2. What residual debt remains more important?

The more important residual debt is:

1. stronger prior numeric traceability and release-facing provenance packaging for frozen terms;
2. site/device qualification closure beyond policy-only harmonization;
3. a site-ready pilot package and first adjudicated canonical pilot freeze with explicit device and ortho-k provenance.

Why this outranks the translator:

- the current multimodal layer already delivers bounded value without raw translation;
- the translator would sit on top of the frozen-term surface whose traceability is still explicitly marked residual;
- the pilot program is still `partial`, so the translator would arrive before the audit substrate needed to evaluate it cleanly.

### 3. What preconditions are still missing for a scientifically clean raw translator?

Missing or not-yet-closed preconditions are:

- stronger numeric traceability closure for frozen priors and terms, beyond current machine-readable coverage, as a release-facing audit surface;
- site/device qualification evidence that complements the existing harmonization policy with site-opening closure;
- a site-ready pilot binder/package with completed local fields and sign-off workflow, not just protocol templates and checklists;
- an adjudicated canonical pilot freeze with enough retained `same_device` / `harmonized_device` cases to evaluate whether any raw-to-hint step is honest and transportable;
- an explicit boundary contract that keeps any future translator at `raw summary -> explicit restriction_hints / provenance flags` only, with no raw-to-core-parameter overclaim.

### 4. Status of the raw translator

`defer_until_traceability`

Reason:

- repo-level release posture is consistent and no longer `P0`-blocked;
- but the next best return is still traceability / provenance hardening plus pilot/site closure;
- opening the translator now would front-load speculative raw-to-hint semantics before the remaining audit substrate is fully closed.

## Why This Is Not `blocked`

This is not `blocked` because:

- the repo-level release posture is internally consistent;
- the multimodal restriction layer is already valid as a research-only optional surface;
- a future translator can be reopened after the missing preconditions are closed.

It is deferred because it is not yet the highest-return next step.

## Recommended Next Prompt

- `next_prompt_id = P014_PRIOR_NUMERIC_TRACEABILITY_HARDENING`

## Deferred

- Do not implement production raw translator code in this prompt.
- Do not add external adapters or raw modality mappings into the core parameter space.
- Optional machine-readable priority JSON is intentionally not added here to avoid opening a new contract subproject during a prioritization-only pass.
