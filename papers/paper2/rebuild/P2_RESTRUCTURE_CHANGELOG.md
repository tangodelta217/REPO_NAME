# P2 Restructure Changelog

Date: `2026-03-26`
Status: `manuscript rebuild complete`
Mode: `repo-first, release-backed`

## Rationale

`P2_MASTER.md` carried the correct scientific boundary, but its visible surface still read like an internal manuscript bundle: explicit title-page scaffolding, a separate `Key Messages` block, sectioning tuned to review or submission prep, and a references section that mixed external sources with internal release controls without explaining the distinction. The rebuild creates a cleaner preprint-style IMRAD manuscript while preserving the source title, the release-backed evidence boundary, and the non-causal, research-only framing fixed by the Paper 2 sign-off stack.

## Step Changelog

### Step 1: Manuscript architecture rebuild

- Created `papers/paper2/manuscript/P2_PREPRINT_MASTER_v2.md`.
- Kept the source title from `P2_MASTER.md` to avoid title drift.
- Replaced title-page tables and unresolved metadata fields with a minimal preprint-safe front matter note.
- Removed visible internal-review and submission-prep scaffolding from the manuscript surface.
- Recast the manuscript as a reader-facing IMRAD flow aligned to the P1-style visual target.

### Step 2: Boundary and narrative cleanup

- Folded the old `Key Messages` content into the abstract, introduction, and discussion instead of keeping a separate panel.
- Converted the structured abstract from nested markdown headings into one `Abstract` section with bold inline lead-ins.
- Reordered methods to move the release anchor, reporting population, provenance gate, replay logic, and endpoint boundary into a clearer scientific sequence.
- Reordered results so the paper now moves from the frozen reporting surface to provenance, endpoints, ranking, and sensitivity.
- Expanded the discussion to add interpretation, explicit non-use, and future validation boundary language without repeating methods prose.

### Step 3: Reference and placeholder handling

- Kept references as a conservative drafting spine rather than inventing final journal metadata.
- Split the reference section into external methodological or topical sources versus release-backed internal scope-control documents.
- Preserved missing numeric insertions as release-backed deferrals instead of fabricating cohort, flow, or ranking values.
- Left figure and table exports out of the rebuilt manuscript because the frozen output files are not repo-visible in the current checkout.

## Section-by-Section Changelog

| Source section in `P2_MASTER.md` | Rebuild action in `P2_PREPRINT_MASTER_v2.md` | Why |
|---|---|---|
| Title | kept unchanged | avoids title drift while preserving the signed-off scientific frame |
| Journal/title-page metadata | removed from visible manuscript surface | unresolved author, affiliation, ORCID, and declaration fields should not appear as placeholders in a preprint-style manuscript |
| Abstract | rewritten as one clean abstract block with bold inline labels | keeps the structured content while matching the simpler preprint-style surface derived from P1 |
| Key Messages | removed as a standalone section | content was redistributed into the abstract, introduction, and discussion to make the paper read like a manuscript rather than a review bundle |
| Introduction | tightened and de-bundled | keeps the reporting problem, non-causal scope, and endpoint hierarchy while removing bundle-like framing and figure callouts |
| Methods | regrouped into six reader-facing subsections | improves flow from design frame to freeze anchor, provenance, replay logic, endpoints, and sensitivity separation |
| Results | regrouped into five sections with a result-surface-first order | makes the narrative move from reporting surface to provenance, endpoints, ranking, and robustness instead of mirroring internal assembly logic |
| Discussion | expanded into interpretation, blocked-state meaning, framework use, strengths, limitations, and future boundary | adds interpretation and non-use language instead of repeating methods and results |
| References | clarified into external versus internal release-backed sources | preserves auditability without pretending internal release controls are ordinary external validation citations |

## Science-Preservation Note

This rebuild is science-preserving and architecture-only at the manuscript level. It does not change the mathematical model, frozen priors, thresholds, ranking semantics, or claims boundary. It keeps the paper observational, methodological, research-only, and non-causal.

## Unresolved Placeholders and Deferred Items

- Author, affiliation, and corresponding-author fields remain omitted because `P2_TITLE_PAGE.md` still carries unresolved human-confirmation placeholders.
- Cohort-flow, stratum, and governance counts remain deferred to direct insertion from frozen release artifacts.
- Final integrated figure and table exports remain deferred because the named frozen output files are not repo-visible in the current checkout.
- Final journal-style shaping of internal artifact-family citations remains deferred to a later human reference pass.
