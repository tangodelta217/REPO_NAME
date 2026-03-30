# Multimodal Raw Translators v1

## Scope

This document freezes a bounded research-only translator layer from summarized or raw-light multimodal sidecars into:

- explicit `restriction_hints`
- explicit `canonicality_hints`
- risk-head-ready multimodal sidecars

It does not:

- parse images
- infer fitted core parameters
- change dynamics, priors, or inference canon
- create causal or clinical outputs

## Evidence Established

- The canonical multimodal layer already contracts feasible boxes only from explicit `restriction_hints`.
- The canonical multimodal layer already supports canonicality restriction and separate non-causal risk heads.
- The `P024` gate authorizes only summarized/raw-light translators with `research_only` and `non_causal` boundaries.

## Working Hypothesis

- A translator can add product and workflow value by machine-authoring the same explicit sidecar hints that users would otherwise write manually.
- That value is cleanest when the translator consumes already-typed interpretation fields, not raw image pixels or black-box scores.

## Design Decision

- The canonical implementation surfaces are:
  - `src/myopia_twin/multimodal/raw_translators.py`
  - `src/myopia_twin/multimodal/translator_registry.py`
- v1 ships exactly two research-only translators:
  - `summarized_choroid_oct_v1`
  - `summarized_posterior_contour_v1`
- The translators emit:
  - translated sidecars compatible with the existing restriction/risk layer
  - explicit `restriction_hints` where allowed
  - explicit `canonicality_hints`
  - quality/provenance warnings

## Translator Surfaces

### `summarized_choroid_oct_v1`

Accepted input:

- summarized or raw-light choroid sidecar
- required fields:
  - `source_id`
  - `acquisition_quality`
  - `provenance_complete`
  - `thickness_interpretation`
  - `cvi_interpretation`
- optional retained summary values:
  - `choroid_thickness_um`
  - `cvi`

Behavior:

- carries the summary values through into a `ChoroidCviSidecar`
- emits research-only `restriction_hints` only from already-categorized interpretations
- does not derive any threshold from the numeric raw-light values themselves
- degrades to review/warning mode when quality or provenance is incomplete

Current hint templates:

- `thin_for_context -> mu0_mm_per_month` envelope
- `low_for_context -> q_eff_per_month` envelope

Correct reading:

- these are authoring templates for explicit hints
- they are not fitted parameter recovery
- they do not claim that the sidecar identified the true latent parameter

### `summarized_posterior_contour_v1`

Accepted input:

- summarized or raw-light posterior contour sidecar
- required fields:
  - `source_id`
  - `acquisition_quality`
  - `provenance_complete`
  - `contour_class`
  - `posterior_staphyloma_suspected`

Behavior:

- carries the summary values through into a `PosteriorContourSidecar`
- emits `canonicality_hints`
- feeds the existing posterior-contour risk head
- emits no parameter-space `restriction_hints`

Current canonicality policy:

- `pathologic_like` or `posterior_staphyloma_suspected = present` -> `restricted`
- `borderline_irregular` -> `review_required`

## Guardrails

- `research_only`
- `non_causal`
- `no_image_parsing`
- `no black-box models`
- `no new latent states`
- `no fitted_params_from_sidecar`
- `no treatment ranking from sidecar alone`
- `no structural efficacy claims from sidecar`

## Speculation

- Transportability of any translator envelope across sites/devices.
- External validity of translator-authored hints in real cohorts.
- Any promotion of these translators into clinical or causal interpretation.

## Examples

Synthetic deidentified examples live in:

- `examples/multimodal_raw_sidecars/summarized_choroid_sidecar_example.json`
- `examples/multimodal_raw_sidecars/summarized_posterior_contour_sidecar_example.json`
