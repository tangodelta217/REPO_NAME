# P2 Captions

## Usage

- Primary journal target for this pass: `BMJ Open Ophthalmology`.
- Main-text selection for the BMJ primary target must choose no more than `5 total` figures/tables from the current figure/table inventories.

## Figure captions

### Figure 1. Study scope and frozen release flow

Conceptual overview of the Paper 2 empirical package, showing how frozen cohort inputs, lineage, bundle provenance, and governance outputs connect to release-backed manuscript reporting. The figure should emphasize auditability and release anchoring rather than clinical workflow.

Boundary check: release-backed and research-only; not a care pathway.

### Figure 2. Treatment provenance and episode construction

Treatment-provenance episode construction from frozen cohort inputs, including treatment class, adherence evidence, switching metadata, washout status, contamination status, and provenance-completeness flags. The figure should show that provenance determines replay eligibility and interpretability.

Boundary check: provenance-aware and non-causal; does not identify treatment effects.

### Figure 3. Observed-treatment replay windows and explicit block reasons

Deterministic replay-window construction by patient, eye, and horizon, together with replay-eligibility states and representative block reasons. Blocked and unevaluable windows should remain visible as part of the reported result surface.

Boundary check: consistency-audit framing only; no causal or efficacy interpretation.

### Figure 4. Governance-state summary under frozen cohorts

Summary of evaluable, blocked, empty, not-run, and insufficient-evidence states across the frozen Paper 2 matrix. Any visualization should preserve the original governance-state categories rather than compress them into binary success language.

Boundary check: governance-state figure, not approval figure.

### Figure 5. Ranking stability as a model-conditioned evidence layer

Ranking stability outputs across supported strata, shown together with explicit block reasons and caveat channels such as confounding sensitivity and prior-dominated signal. The figure should communicate bounded interpretability under replay-eligible windows.

Boundary check: model-conditioned and research-only; not therapeutic superiority.

## Table captions

### Table 1. Intended use, intended non-use, and truth hierarchy for Paper 2

Boundary table defining what Paper 2 is intended to report, what it explicitly does not claim, and how established evidence, working hypothesis, design decision, and speculation are separated in manuscript wording.

Boundary check: keep non-clinical and non-causal wording explicit.

### Table 2. Analysis strata and governance-state semantics

Definitions of the main Paper 2 reporting strata and governance-state labels used in methods and results, including regime, horizon, analysis track, device stratum, and visible blocked or insufficient-evidence states.

Boundary check: definitions only; no implied threshold approval.

### Table 3. Frozen empirical outputs by evidence layer

Release-backed summary of the empirical outputs reported in Paper 2, separating forecast summaries, low-confidence burden, ranking stability, provenance auditability, and synthetic recovery by support type and interpretive scope.

Boundary check: keep engineering, observational, and synthetic support distinct.

### Table 4. Known boundaries, exclusions, and non-claims

Explicit summary of the main exclusions and interpretation limits of the release-backed paper, including blocked thresholds, non-causal replay, `mixed_unharmonized` exclusions, and the absence of clinical-readiness or external-transportability claims.

Boundary check: limitations stay visible in main-text wording.
