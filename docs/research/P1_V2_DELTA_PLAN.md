# P1 v2 Delta Plan

## Purpose

This document is the final rewrite-audit delta plan for `P1_v2`.

It answers:

- what can remain almost intact;
- what needs substantial rewrite;
- what moves to appendix;
- what moves to ancillary;
- what claims must be hardened;
- what wording must be deleted or softened;
- which new sections or subsections should appear.

This is a rewrite plan only.
It does not rewrite the manuscript.

## Readiness Summary

### General readiness

`P1_v2` is **high-readiness for controlled manuscript rewrite, not yet ready for final submission packaging**.

Correct reading:

- the scientific backbone is already stable;
- the claim/no-claim boundary is now much stronger than in the current `arXiv v1` source;
- proofs, figures, captions, ancillary material, and software-companion wording now exist as governed repo surfaces;
- the remaining work is editorial integration and consistency, not reopening model science.

Not yet true:

- final `P1_v2` source is not assembled;
- submission bundle is not yet synchronized to the new governed surfaces;
- archive/public-release facts remain unresolved and must stay unresolved in manuscript wording.

## Evidence Established

- The main deterministic three-state backbone remains stable and supported by spec and runtime.
- `AL` as primary structural endpoint and `SER/SE` as required secondary output remains strong.
- The orthokeratology direct optical/corneal channel remains strong and should stay central.
- The claim boundary is now machine-readable through `P1_CLAIM_ARTIFACT_TEST_CROSSWALK_v1`.
- The proof surface is now explicitly partitioned into:
  - `proved`
  - `proof sketch`
  - `operational conjecture`
- `P1_v2` figure/table assets now exist and are reproducible from governed repo artifacts.
- The software companion and availability block is now frozen and manuscript-ready.

## Working Hypothesis

- `P1_v2` will read better if it becomes more compact in main text and moves governance-heavy detail into appendix or ancillary.
- The current source is strongest when read as a foundational theory/specification paper, not as a “bigger methods/results” paper.

## Design Decision

- `P1_v2` should preserve the current section-level scientific spine but reduce duplication and move lower-level proof/governance detail out of main text.
- The rewrite should favor one clean manuscript path anchored to:
  - governed figures/tables;
  - proof appendix;
  - ancillary pack;
  - software companion statement.
- `Truth Status`, `Formal Propositions`, and `Verifiable Predictions` should remain visible, but not at manuscript cost if better framed through appendix/table support.

## What Can Stay Almost Intact

These sections are close to target and should be treated as `tighten_not_reinvent`:

1. `Abstract`
   - keep the current high-level backbone and non-claim framing;
   - tighten only for companion/availability alignment and wording economy.
2. `2. State-Space Formulation`
   - preserve equations, units, state definition, and endpoint asymmetry;
   - keep this as the mathematical anchor.
3. `3. Provenance-Aware Observation Operator`
   - preserve the conceptual separation of latent state, observation, and provenance;
   - tighten language to point to policy-governed observation semantics rather than generic prose alone.
4. `5. Admissible State Space and Invariants`
   - preserve the monotonicity guard and non-normative operating-point reading;
   - tighten cross-reference to the proof appendix and lineage surfaces.
5. `7. Set-Valued Inference`
   - preserve the core argument and feasible-set definition;
   - make the runtime-backed abstention/set-valued boundary more explicit.
6. `12. Limitations and Scope`
   - preserve the core limitations;
   - update to match the current stronger no-claim wording exactly.

## What Requires Substantial Rewrite

These sections are scientifically aligned but editorially outdated or too diffuse:

1. `1. Introduction`
   - current issue:
     - too much clinical-background and epidemiology detail is mixed with manuscript-governance signaling;
     - it still points to old main-text packaging choices and older figure/table logic.
   - rewrite target:
     - concise motivation;
     - explicit scientific contribution;
     - explicit non-claims;
     - one paragraph previewing companion/ancillary support.
2. `4. Hybrid Treatment-Memory Dynamics`
   - current issue:
     - conceptually useful, but longer than needed for main text;
     - auxiliary exposure-memory wording risks bloating the foundational story.
   - rewrite target:
     - keep the hybrid-memory idea;
     - shorten derivational detail;
     - defer auxiliary-memory formalization to appendix or a note.
3. `6. Observability and Identifiability by Regimes A/B/C/D`
   - current issue:
     - strong material, but it duplicates later inferential-boundary discussion;
     - needs tighter alignment with the new `Fig03/Table` surfaces and proof sketch status.
   - rewrite target:
     - make the regime ladder more compact;
     - keep ceiling semantics, not theorem-like tone.
4. `8. Robust Scenario Analysis with Abstention`
   - current issue:
     - concept is right, but current wording can still read slightly too close to an operational “tool” narrative.
   - rewrite target:
     - emphasize output boundary and abstention;
     - keep “model-conditioned” and non-causal language highly visible.
5. `9. Multimodal Initialization, Not Multimodal Dynamics`
   - current issue:
     - current source predates the new translator gate, translator docs, and bounded evaluation protocol;
     - it now underspecifies the actual research-only boundary.
   - rewrite target:
     - explicitly say multimodal is restriction/canonicality-side information only;
     - mention research-only, non-causal, no parameter inference from sidecars.
6. `10. Synthetic Falsification Program and Verifiable Predictions`
   - current issue:
     - currently mixes falsifiers, future program, and manuscript-level predictions;
     - risks reading like a proto-results section.
   - rewrite target:
     - keep falsifiability logic;
     - compress prediction language;
     - send most operational detail to appendix or ancillary.
7. `11. Discussion`
   - current issue:
     - repeats contributions already made in Introduction and prior sections;
     - still carries some older comparison/positioning language.
   - rewrite target:
     - shorter synthesis;
     - sharper fit to claim hierarchy and repo-backed boundaries.
8. `Truth Status of the Main Claims`
   - current issue:
     - strong concept, but should now harmonize exactly with the crosswalk truth labels.
   - rewrite target:
     - align wording with:
       - `established_evidence`
       - `working_hypothesis`
       - `design_choice`
       - `speculation / enforced no-claim`
9. `Formal Propositions`
   - current issue:
     - current main text still tries to carry too much proposition detail.
   - rewrite target:
     - main text should carry only short proposition statements and status labels;
     - the proofs belong in the appendix.

## What Moves To Appendix

Move or keep in appendix:

1. Full derivations for Proposition 1 and Proposition 2.
2. Extended proof sketches for Proposition 3 and Proposition 5.
3. Full set-valued semantics proof framing for Proposition 4.
4. Explicit operational-conjecture framing for Proposition 6.
5. Canonical notation and units block if the main text becomes too dense.
6. Auxiliary exposure-memory formalization if retained.
7. Extended falsifier and synthetic-program examples if they make the main text feel like a methods/results paper.

Primary appendix anchor:

- `docs/research/P1_PROOF_APPENDIX_v1.md`
- optional TeX integration:
  - `papers/paper1/manuscript/P1_PROOF_APPENDIX_v1.tex`

## What Moves To Ancillary Pack

These should be cited, not recopied into main text:

1. Software metadata pack.
2. Credibility evidence pack.
3. Release posture and context-of-use contracts.
4. Prior lineage manifests.
5. Paper 2 bundle contract and RO-Crate profile only as packaging/governance references.
6. Pilot/site/device qualification surfaces.
7. Canonical pilot freeze mock policy.
8. Multimodal gate status and translator evaluation protocol.

Primary ancillary anchor:

- `docs/research/P1_ARTIFACT_PACK_v1.md`
- `release/p1_ancillary_pack/`

## Claims That Must Be Hardened

The following claims should be written more conservatively and explicitly:

1. `three-state deterministic system`
   - write as:
     - canonical v1 design choice with runtime/spec support;
   - do not write as:
     - established biological truth.
2. `provenance-aware observation`
   - write as:
     - explicit design choice with runtime and policy enforcement;
   - do not write as:
     - universal observational solution.
3. `set-valued inference`
   - write as:
     - correct inferential object under non-uniqueness within this framework;
   - do not write as:
     - universally superior inference doctrine.
4. `multimodal support`
   - write as:
     - restriction/canonicality/initialization-side support only;
   - do not write as:
     - multimodal state enrichment or validated imaging-driven improvement.
5. `sparse-data usefulness`
   - write as:
     - working hypothesis / scientifically useful formulation;
   - do not write as:
     - demonstrated empirical advantage.

## Phrases To Delete Or Soften

Delete or replace these classes of wording in `P1_v2`:

1. `no ancillary files`
   - obsolete after `P1_ARTIFACT_PACK_v1`.
2. `technical supplement reserved for a future version only`
   - obsolete after `P1_PROOF_APPENDIX_v1`.
3. wording that implies:
   - archive completion;
   - public DOI;
   - public repository URL already fixed;
   - software license already fixed.
4. wording that implies:
   - validated software;
   - clinical readiness;
   - clinical decision support.
5. wording that implies:
   - validated multimodal translator;
   - multimodal parameter inference;
   - therapeutic ranking from sidecars.
6. phrases that sound theorem-strong for Prop. 3, Prop. 5, or Prop. 6.
7. duplicated phrasing that restates the same non-claim in Introduction, Discussion, and Limitations with no new information.

## New Sections Or Subsections That Should Appear

Add or make explicit in `P1_v2`:

1. `Software companion / availability / reproducibility`
   - near the back matter or in a manuscript-facing availability section.
2. `Companion-artifact note` in Introduction or end-of-paper transition
   - one short pointer to ancillary support, not a long governance essay.
3. `Truth-status alignment` note
   - either in the claims section or as a compact intro sentence before the truth-hierarchy table.
4. `Appendix pointer for propositions`
   - one sentence in main text that tells the reader where full proofs and proof sketches now live.

## Recommended P1_v2 Main-Text Architecture

Recommended target shape:

1. Title / abstract
2. Introduction and scope boundary
3. Canonical state-space formulation
4. Provenance-aware observation and treatment semantics
5. Inferential boundary by regimes and set-valued inference
6. Scenario analysis, abstention, and multimodal boundary
7. Falsifiability and limitations
8. Discussion / contribution framing
9. Software companion / availability / reproducibility statement
10. References

Then:

- Appendix: proofs, proof sketches, and optional technical formalization
- Ancillary: artifact pack and governed companion surfaces

## Section-Level Rewrite Priorities

Priority order for rewrite:

1. Introduction
2. Multimodal boundary section
3. Formal propositions handling
4. Software companion / availability insertion
5. Regimes and scenario-analysis compaction
6. Discussion and limitations deduplication

## Delta Completion Criteria

`P1_v2` rewrite should be considered complete only when:

- the main text no longer says or implies `no ancillary files`;
- the main text points to the governed companion surfaces honestly;
- proposition status in main text matches the proof appendix exactly;
- truth-status language matches the claim crosswalk exactly;
- figure/table references match `P1_FIGURE_TABLE_PLAN_v2`;
- multimodal wording matches the gate and evaluation protocol;
- no archive, DOI, license, public-URL, clinical-readiness, or validated-software claims are invented.

## Ready / Not Ready

### Ready now

- section-by-section rewrite planning
- source bootstrap for `P1_v2`
- controlled manuscript integration of figures, tables, appendix, and companion wording

### Not ready now

- final submission bundle
- final availability wording with exact public link/access route
- archive-backed or DOI-backed wording

