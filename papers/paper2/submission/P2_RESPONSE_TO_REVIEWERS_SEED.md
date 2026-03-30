# P2 Response To Reviewers Seed

## Usage

- Seed only.
- Use for expected objections in a research-only empirical manuscript.
- Do not answer with unsupported numerics, new artifacts, or claims beyond the frozen release package.

## Response header

- Manuscript title: `Release-Backed Empirical Evaluation of Treatment Provenance, Observed-Treatment Replay, and Model-Conditioned Ranking Stability in a Deterministic Pediatric Myopia Digital Twin`
- Journal: `TBD`
- Revision round: `TBD`

## Standard response framing

- Thank the reviewers briefly and directly.
- Distinguish clarification, editorial revision, and out-of-scope request.
- Anchor responses in the frozen release package, the claims boundary, the evidence ledger, and the reporting checklist.

## Expected objections and conservative response seeds

### 1. "This reads like a clinical validation paper."

- Response seed: `We have clarified throughout the manuscript that Paper 2 is a research-only empirical paper anchored to a frozen release package. It does not claim validation for care, threshold approval, or deployment readiness.`

### 2. "Observed-treatment replay should support causal treatment-effect claims."

- Response seed: `Observed-treatment replay is used here as a model-conditioned consistency audit under observational support. We do not interpret replay outputs as identified causal treatment effects, and we revised the text to keep that boundary explicit in the Abstract, Methods, Discussion, and Applicability sections.`

### 3. "Ranking stability implies the best treatment."

- Response seed: `We do not interpret ranking stability as therapeutic superiority or absolute efficacy. In the revised manuscript, ranking stability remains a bounded, model-conditioned evidence layer limited to replay-eligible windows and accompanied by explicit block reasons and confounding-sensitive caveats.`

### 4. "Why are blocked and empty states shown so prominently?"

- Response seed: `The frozen release package preserves explicit governance states rather than collapsing unsupported conditions into a simplified success narrative. We retained blocked, empty, not-run, and insufficient-evidence states because they are part of the empirical result surface and define the interpretation boundary of the paper.`

### 5. "Thresholds should be finalized in the paper."

- Response seed: `Threshold approval is outside the scope of the current release-backed manuscript. The closed package explicitly keeps thresholds blocked or unapproved pending governance, and we preserved that wording rather than converting candidate states into approved thresholds.`

### 6. "Treatment provenance seems overly conservative."

- Response seed: `The provenance rules are intentionally conservative because replay interpretation depends on identifiable treatment class, adherence evidence, switching history, and washout or contamination status. We prefer explicit blocking to silent overinterpretation in fit-dependent windows.`

### 7. "Why keep same-device and harmonized-device strata separate?"

- Response seed: `Those strata remain separated by design to preserve auditability and to avoid overstating comparability across measurement contexts. We therefore kept that separation explicit in both the Methods and the Results.`

### 8. "Synthetic recovery should be presented as recovery of true patient parameters."

- Response seed: `We do not interpret synthetic recovery as recovery of real-patient latent truth. The manuscript states that recovery evidence is pilot-informed and synthetic, generated under the frozen model and priors, and should be read only within that design envelope.`

### 9. "The paper should claim external validity or transportability."

- Response seed: `External transportability beyond the frozen release package is not established in the current paper. We therefore avoid generalizability claims and keep applicability limited to the released research context.`

### 10. "Low-confidence cases and blocked windows could be moved out of the main paper."

- Response seed: `We retained low-confidence burden and blocked-state visibility in the main manuscript because they are part of the interpretation boundary, not optional metadata. Removing them from the main text would make the paper easier to read but less scientifically faithful to the release.`

### 11. "This should be framed as a comparative-effectiveness study."

- Response seed: `We have clarified that the manuscript is not a comparative-effectiveness study. Ranking stability is presented only as a model-conditioned evidence layer under replay-eligible windows, not as a definitive comparator of treatment benefit.`

### 12. "Applicability to routine care should be emphasized."

- Response seed: `We have kept applicability deliberately narrow. The manuscript may be informative for research reporting, provenance-aware evaluation, and validation planning, but it does not support routine-care use, approved thresholds, or care-facing decision claims.`

## Reusable short blocks

### Research-only boundary

- Template: `We revised the manuscript to keep Paper 2 framed as a research-only empirical paper anchored to a frozen release package rather than as a clinical validation study.`

### Causality boundary

- Template: `We do not interpret observed-treatment replay or ranking outputs as causal treatment effects, and we revised the text to keep the analysis explicitly model-conditioned.`

### Scope boundary

- Template: `The manuscript is intended to report what can be stated conservatively from the closed release package. It is not intended to finalize thresholds, claim external validity, or establish comparative treatment benefit.`

### Ranking boundary

- Template: `Ranking stability is presented as a replay-qualified, model-conditioned evidence layer with explicit block reasons and confounding-sensitive caveats, not as definitive therapeutic ranking.`

### Applicability boundary

- Template: `Applicability is limited to the frozen research context of the release package and should not be read as readiness for routine clinical use or as external transportability by default.`

## Reviewer comment log

| reviewer | comment id | comment summary | response owner | response status | manuscript action |
|---|---|---|---|---|---|
| `TBD` | `TBD` | `TBD` | `TBD` | `TBD` | `TBD` |
