# P1 Source Map

## Purpose

Map the live `P1_v2` manuscript to the sources that now govern the hardened bibliography.

This map distinguishes three classes explicitly:

- external literature that is formally cited in the manuscript;
- repo/internal governed artifacts that remain companion materials and do not enter the numbered bibliography;
- design-choice surfaces that remain intentionally uncited because they are project closures rather than external evidence claims.

| manuscript section | primary repo source | external citations actually used in live source | support sufficiency | notes |
|---|---|---|---|---|
| Abstract | `papers/paper1/manuscript/P1_MASTER.md`; `papers/paper1/manuscript/P1_ABSTRACT.md` | `none` | `sufficient` | abstract remains uncited to preserve a clean journal-style summary; claims are expanded and supported in later sections |
| Introduction and scope | `papers/paper1/manuscript/P1_MASTER.md`; `docs/research/PAPER_1_THEORY.md` | `Wolffsohn2019IMITrials`; `Wildsoet2019IMIInterventions`; `Jones2025IMIInstrumentation` | `sufficient` | supports pediatric myopia as a longitudinal structural problem and the AL/SE/ortho-k framing actually stated in the text |
| Canonical state-space formulation | `spec/MATH_MODEL_v1.md`; `docs/adr/ADR-0004-minimal-publicable-dynamics.md` | `none required` | `sufficient` | three-state closure, monthly grid, frozen terms, and invariants remain repo design decisions rather than imported external claims |
| Provenance-aware observation and treatment semantics | `spec/MATH_MODEL_v1.md`; `spec/INFERENCE_SPEC_v1.md`; `docs/clinical/*.md` | `Wolffsohn2019IMITrials`; `Jones2025IMIInstrumentation`; `Penaranda2024Cycloplegia`; `Wildsoet2019IMIInterventions`; `Wu2009ResidualFlattening` | `sufficient` | only the external measurement and orthokeratology claims are cited; same-device, software-lineage, and support-status semantics remain repo governance |
| Inferential boundary by regimes and set-valued inference | `spec/INFERENCE_SPEC_v1.md`; `docs/adr/ADR-0005-inference-tiering-by-data-regime.md` | `Wildsoet2019IMIInterventions` | `sufficient` | regime ladder and support statuses remain design choices; orthokeratology non-equivalence sentence is externally supported |
| Scenario analysis and multimodal boundary | `docs/research/PAPER_1_THEORY.md`; `docs/research/MULTIMODAL_*` | `Wildsoet2019IMIInterventions` | `sufficient` | only the orthokeratology optical/corneal caution is externally cited; multimodal translator governance remains internal |
| Falsification program | `docs/research/PAPER_1_THEORY.md`; `spec/INFERENCE_SPEC_v1.md` | `Wildsoet2019IMIInterventions`; `Wu2009ResidualFlattening` | `sufficient` | orthokeratology falsifier wording is tied to external literature; remaining falsifier classes are internal design or hypothesis surfaces |
| Discussion and truth-status tables | `papers/paper1/manuscript/P1_MASTER.md`; `docs/research/P1_CLAIM_ARTIFACT_TEST_CROSSWALK_v1.md` | `none added beyond earlier sections` | `sufficient` | discussion summarizes already cited external claims and repo-governed boundaries without adding new external-literature obligations |
| Software companion and appendices | `docs/research/P1_SOFTWARE_COMPANION_STATEMENT_v1.md`; ancillary pack surfaces | `none` | `sufficient` | software, availability, release posture, proof notes, and crosswalk appendices remain repo/internal companion material only |
| References | `papers/paper1/p1_v2/sections/13_references.tex`; `papers/paper1/sources/P1_REFERENCES_MASTER.bib` | `Wolffsohn2019IMITrials`; `Wildsoet2019IMIInterventions`; `Jones2025IMIInstrumentation`; `Penaranda2024Cycloplegia`; `Wu2009ResidualFlattening` | `hardened` | live manuscript bibliography now contains only external sources explicitly cited in the current source |
