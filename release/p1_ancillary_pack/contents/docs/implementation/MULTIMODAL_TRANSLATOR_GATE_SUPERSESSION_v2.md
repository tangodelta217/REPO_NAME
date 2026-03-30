# Multimodal Translator Gate Supersession v2

## Purpose

Resolve formally whether the `defer_until_traceability` decision from `P013` still stands after `P014` through `P023`, or whether the repo now supports a bounded `research_only` gate for optional multimodal raw translators.

This note is governance only.
It does not implement a translator.
It does not change the core dynamics, priors, or inference canon.

The machine-readable companion is:

- `data/contracts/multimodal_translator_gate_status_v2.json`

## Evidence Established

- `P013` deferred the raw translator because the repo still lacked:
  - coefficient-level numeric traceability;
  - release-facing credibility packaging;
  - hard site/device harmonization closure;
  - site-ready pilot packaging.
- Those cited repo-level prerequisites are now materially closed:
  - `P014` closed line-by-line frozen-term lineage;
  - `P015` packaged credibility evidence;
  - `P016` froze site/device qualification and harmonization policy;
  - `P017` created a validated starter packet;
  - `P020` rebaselined release posture and closed `B04/B05` for repo scope;
  - `P023` added a reproducible site-opening checklist and mock-audit surface.
- The current release posture remains:
  - optional research layers unblocked by release posture;
  - `COU_PILOT_DATA_INGESTION = partial`;
  - `COU_CLINICAL_DECISION_SUPPORT = blocked`.
- The multimodal layer already remains bounded to:
  - explicit `restriction_hints`;
  - canonicality restriction;
  - separate rule-based risk heads;
  - no new latent states;
  - no causal interpretation.
- The repo still does **not** have:
  - local site execution/sign-off already completed;
  - an adjudicated canonical pilot freeze;
  - evidence that any raw-sidecar translator is transportable across sites/devices;
  - support for image parsing or direct sidecar-to-core-parameter inference.

## Working Hypothesis

- After `P014` through `P023`, the remaining missing pieces are no longer the same blockers that justified `defer_until_traceability` in `P013`.
- The missing real-site freeze now blocks validation, transport, and claim expansion, but does not by itself block a tightly bounded, research-only translator that:
  - consumes schema-clear summarized sidecars or raw-light sidecars;
  - emits only `restriction_hints`, `canonicality_hints`, or provenance/quality flags;
  - stays explicitly non-causal.

## Design Decision

- `P013` is now materially superseded for a **bounded** raw-translator gate.
- Final gate status for this prompt: `authorized_research_only`.
- This is not `implement_now` in the old broad sense.
- This is a narrower authorization:
  - the translator may open only as a research-only, non-causal auxiliary layer;
  - it may not parse images directly;
  - it may not infer core parameters from sidecars;
  - it may not weaken the current pilot or release posture.

## Explicit Answers

### 1. Are the reasons for `defer_until_traceability` from `P013` now satisfied?

Yes, materially.

Satisfied reasons:

- line-by-line numeric traceability: satisfied by `P014`;
- release-facing credibility packaging: satisfied by `P015` and synchronized in `P020`;
- hard site/device harmonization policy: satisfied by `P016`;
- site-facing pilot packet / site-opening workflow: satisfied at repo-governance level by `P017` and `P023`.

Not satisfied as a broader evaluation program:

- local site execution is still pending;
- adjudicated canonical pilot freeze is still absent.

Those remaining gaps no longer justify `still_deferred` for a bounded research-only translator.
They do justify continued prohibition on stronger claims.

### 2. Is anything still missing from site-opening / protocol / release posture?

Yes.

Still missing:

- a real site opened beyond mock-audit rehearsal;
- a real adjudicated canonical pilot freeze;
- any evidence that raw-sidecar translator behavior is transportable or externally validated.

What is **not** missing anymore at repo-governance scope:

- traceability closure;
- credibility packaging;
- device harmonization policy;
- starter-packet closure;
- site-opening checklist/audit surface;
- release-posture coherence.

### 3. Final gate status

`authorized_research_only`

Reason:

- the original `P013` defer was justified by missing repo-governance substrate;
- that substrate is now materially in place;
- the remaining residuals constrain claims and validation, not the existence of a bounded auxiliary translator.

### 4. Allowed translator types

Allowed:

- `summarized_sidecar_only`
- `raw_light_only`
- `no_image_parsing`
- `no_parameter_inference_from_sidecars`

Meaning:

- summarized or raw-light sidecars may be translated into explicit hints;
- image pixels, OCT volumes, or fundus photos are not parsed here;
- translators may emit `restriction_hints`, `canonicality_hints`, and provenance/quality warnings only;
- translators may not emit `mu0`, `q_eff`, `response_gain`, or any other core parameter estimate as if inferred from modality data.

## Why This Is Not `still_deferred`

It is not `still_deferred` because the explicit reasons recorded in `P013` are no longer open repo-level residuals.

If the repo kept the gate deferred after `P023`, the defer would no longer be “until traceability”.
It would instead be “until real-site evaluation”.

That is a different gate.
This prompt resolves only the original `P013` defer decision.

## Why This Is Not `blocked`

It is not `blocked` because:

- release posture is coherent;
- multimodal restriction canon is already frozen and bounded;
- there is no governance inconsistency requiring human stop-review;
- a future translator can be constrained tightly enough to preserve current boundaries.

## Required Implementation Boundary For Any Future `P025`

Any future implementation must preserve all of the following:

- `research_only`
- `non_causal`
- output restricted to `restriction_hints`, `canonicality_hints`, or provenance/quality flags
- no new latent states
- no changes to core dynamics
- no external adapters
- no image parsing
- no black-box models
- no parameter inference from sidecars

Preferred first examples if implemented later:

- summarized choroid/OCT sidecar
- summarized posterior contour sidecar

## Residuals That Stay Open Even With This Gate

- `COU_PILOT_DATA_INGESTION` remains `partial`
- local site execution/sign-off remains absent
- adjudicated canonical pilot freeze remains absent
- transportability and external validation remain absent
- clinical decision support remains blocked

## Recommended Next Prompt

- `next_prompt_id = P025_OPTIONAL_MULTIMODAL_RAW_TRANSLATOR_IMPLEMENTATION_V2`

## Deferred

- do not implement the translator in this prompt;
- do not reinterpret this gate as image-model authorization;
- do not use future translators to claim causal or clinical parameter recovery from multimodal sidecars.
