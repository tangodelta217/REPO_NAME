# P2 Main-Text Visual Plan

Date: `2026-03-26`
Status: `main-text design plan only`
Mode: `repo-first`

## Purpose

This document defines the minimum viable main-text figure and table set for `Paper 2` after the preprint rebuild in `papers/paper2/manuscript/P2_PREPRINT_MASTER_v2.md`.

The goal is not to maximize item count. The goal is to give `Paper 2` the same rhetorical structure that `Paper 1` achieved in its arXiv surface:

- main-text visuals carry the argument, not just decorate it;
- at least one main-text table carries the claims boundary and limitations;
- high-risk interpretation surfaces remain visible in the primary manuscript;
- blocked or caveated states are not displaced into a later supplement-only route.

## P1-Derived Design Rules

The best local `P1` visual reference remains:

- `preprints/arxiv_p1/final_pdf/P1_arxiv_v1.pdf`
- `preprints/arxiv_p1/source_bundle/P1_arxiv_v1.tex`

Visual-role principles extracted from `P1`:

1. A main-text figure should do one argumentative job clearly.
2. Boundary logic belongs in the main manuscript, not only in back matter.
3. Captions should read as scientific prose, not label fragments.
4. High-risk claims need adjacent caveat structure in the same visual.
5. A small, disciplined set is better than a larger set that makes the paper read like an internal packet.

Applied to `P2`, that means the main-text set should privilege:

- provenance;
- replay construction;
- governance-state visibility;
- ranking caveat structure;
- explicit non-claims and exclusions.

## Final Recommended Main-Text Set

Under the current `5 total figures/tables` cap, the recommended main-text set remains:

1. `Figure 2` -> Treatment provenance and episode construction
2. `Figure 3` -> Observed-treatment replay windows and explicit block reasons
3. `Figure 4` -> Governance-state summary under frozen cohorts
4. `Figure 5` -> Ranking stability as a model-conditioned evidence layer
5. `Table 4` -> Known boundaries, exclusions, and non-claims

This is the strongest P1-aligned set under the current cap because it reproduces the same functional pattern:

- a backbone or semantics figure that explains how the paper works;
- a boundary-bearing results figure that keeps unsupported states visible;
- a high-risk interpretation figure with inseparable caveats;
- a main-text boundary table that prevents overclaim.

`Figure 1` and `Table 1` are rhetorically valuable, but under the five-item cap they are more recoverable from prose than the provenance, replay, governance, ranking, and non-claim surfaces.

## Main-Text Item Specifications

### Figure 2. Treatment provenance and episode construction

- Scientific role:
  - `P2` equivalent of a P1 backbone or semantics figure.
  - Shows how frozen treatment history becomes auditable episode-level replay-eligibility metadata.
  - Prevents the paper from treating treatment labels as self-sufficient analytic units.
- Exact placement:
  - `2. Methods`
  - subsection `Treatment Provenance and Episode Construction`
  - place immediately after the paragraph ending:
    - `The point of episode construction was to preserve the conditions under which a later window could still be discussed safely.`
  - recommended in-text callout:
    - `Figure 2 shows how frozen treatment-provenance fields are carried into episode construction and replay-eligibility gating.`
- Build status:
  - `blocked for final materialization; publication-grade placeholder plan ready`
- Exact artifact dependency list:
  - `docs/implementation/PAPER2_RANKING_EVIDENCE_PIPELINE_v1.md`
  - `papers/paper2/figures/P2_CAPTIONS.md`
  - `papers/paper2/figures/P2_FIGURE_INVENTORY.md`
  - `papers/paper2/figures/P2_PRODUCTION_SPECS.md`
  - `papers/paper2/sources/P2_SOURCE_MAP.md`
  - `treatment_provenance_manifest.json`
- Caption draft:
  - `Treatment-provenance episode construction from the frozen Paper 2 inputs. Exposure start and stop metadata, switching, adherence evidence, washout status, contamination status, device lineage, cycloplegia context, provenance-completeness flags, and auditable reason codes are carried forward into episode-level replay-eligibility gating. Provenance is shown as a gate on interpretability, not as a confounding solution or treatment-effect estimator.`

### Figure 3. Observed-treatment replay windows and explicit block reasons

- Scientific role:
  - central methods-to-results bridge;
  - makes replay logic legible in the same way P1 used its main-text figures to keep inferential boundaries explicit;
  - ensures blocked windows remain part of the paper's result surface.
- Exact placement:
  - `2. Methods`
  - subsection `Replay-Window Construction and Operational States`
  - place immediately after the paragraph ending:
    - `This overlay did not replace the frozen governance categories. It made the interpretation boundary more visible.`
  - recommended in-text callout:
    - `Figure 3 summarizes deterministic replay-window construction together with the eligibility states and explicit block reasons that remain visible in the reported surface.`
- Build status:
  - `blocked for final materialization; publication-grade placeholder plan ready`
- Exact artifact dependency list:
  - `docs/implementation/PAPER2_RANKING_EVIDENCE_PIPELINE_v1.md`
  - `papers/paper2/figures/P2_CAPTIONS.md`
  - `papers/paper2/figures/P2_FIGURE_INVENTORY.md`
  - `papers/paper2/figures/P2_PRODUCTION_SPECS.md`
  - `papers/paper2/sources/P2_SOURCE_MAP.md`
  - `observed_treatment_replay_windows.csv`
  - `ranking_block_reasons.csv`
- Caption draft:
  - `Deterministic replay-window construction by patient, eye, and horizon, shown together with replay-eligibility states and representative block reasons. For each requested horizon, the latest training cut that still admits the evaluation cut is retained, and blocked or unsupported windows remain visible rather than being silently dropped. Replay is presented as a model-conditioned consistency audit, not as a causal design or treatment-effect estimate.`

### Figure 4. Governance-state summary under frozen cohorts

- Scientific role:
  - `P2` equivalent of a hard boundary figure;
  - makes the frozen reporting matrix visible without turning it into pass or fail language;
  - carries the empirical result surface of evaluable, blocked, empty, not-run, and insufficient-evidence states.
- Exact placement:
  - `3. Results`
  - subsection `Frozen Reporting Surface`
  - place immediately after the paragraph ending:
    - `The paper therefore reports a surface of supported and unsupported states, not a single consolidated performance verdict.`
  - recommended in-text callout:
    - `Figure 4 makes the frozen governance-state surface explicit and keeps blocked, empty, not-run, and insufficient-evidence states visible as result semantics rather than editorial debris.`
- Build status:
  - `blocked for final materialization; publication-grade placeholder plan ready`
- Exact artifact dependency list:
  - `docs/implementation/PAPER2_RELEASE_PACKAGE_v1.md`
  - `papers/paper2/figures/P2_CAPTIONS.md`
  - `papers/paper2/figures/P2_FIGURE_INVENTORY.md`
  - `papers/paper2/figures/P2_PRODUCTION_SPECS.md`
  - `papers/paper2/sources/P2_SOURCE_MAP.md`
  - `paper2_acceptance_snapshot.json`
  - `paper2_acceptance_table.csv`
- Caption draft:
  - `Governance-state summary across the frozen Paper 2 reporting matrix. Evaluable, blocked, empty, not-run, and insufficient-evidence cells are preserved as distinct semantic categories rather than compressed into binary success language. If threshold context is shown, it remains unapproved pending governance and is not presented as an approval surface.`

### Figure 5. Ranking stability as a model-conditioned evidence layer

- Scientific role:
  - highest-risk figure and therefore mandatory in main text;
  - P2 equivalent of a visually inseparable claim-and-boundary figure;
  - keeps ranking output and caveat channels adjacent so the paper cannot be read as a treatment leaderboard.
- Exact placement:
  - `3. Results`
  - subsection `Ranking Stability Within Replay-Eligible Windows`
  - place immediately after the paragraph ending:
    - `The manuscript therefore reports ranking stability only in the same breath as its eligibility conditions and caveat channels.`
  - recommended in-text callout:
    - `Figure 5 presents ranking stability only within replay-eligible strata and keeps caveat channels and blocked states adjacent to the ordering output.`
- Build status:
  - `blocked for final materialization; publication-grade placeholder plan ready`
- Exact artifact dependency list:
  - `docs/implementation/PAPER2_RANKING_EVIDENCE_PIPELINE_v1.md`
  - `papers/common/CROSS_PAPER_BOUNDARY_CHECK.md`
  - `papers/common/FIGURE_TABLE_ART_DIRECTION.md`
  - `papers/paper2/figures/P2_CAPTIONS.md`
  - `papers/paper2/figures/P2_FIGURE_INVENTORY.md`
  - `papers/paper2/figures/P2_PRODUCTION_SPECS.md`
  - `papers/paper2/sources/P2_SOURCE_MAP.md`
  - `ranking_stability_table.csv`
  - `ranking_block_reasons.csv`
  - `paper2_ranking_report.md`
- Caption draft:
  - `Ranking stability across replay-eligible strata, shown together with explicit caveat channels and blocked states. The display keeps \`primary_D\` separate from \`sensitivity_only\`, same-device contexts separate from harmonized-device contexts, and \`mixed_unharmonized\` outside fit-dependent evaluable claims. Ranking remains model-conditioned and research-only; it is not therapeutic superiority, comparative effectiveness, or causal benefit.`

### Table 4. Known boundaries, exclusions, and non-claims

- Scientific role:
  - direct P2 counterpart to the P1 limitations or claims-boundary tables;
  - carries the paper's interpretive discipline in a compact main-text form;
  - keeps exclusions and non-use visible where readers actually make conclusions.
- Exact placement:
  - `4. Discussion`
  - subsection `Limitations and Explicit Non-Use`
  - place immediately after the first paragraph ending:
    - `External transportability, clinical readiness, and comparative-effectiveness claims remain outside the support of the frozen package.`
  - recommended in-text callout:
    - `Table 4 summarizes the exclusions, blocked thresholds, and non-claims that define the interpretation boundary of the release-backed Paper 2 manuscript.`
- Build status:
  - `buildable now from local source documents`
- Exact artifact dependency list:
  - `docs/paper2/PAPER2_CLAIMS_BOUNDARY_v1.md`
  - `docs/paper2/PAPER2_REPORTING_CHECKLIST_v1.md`
  - `docs/paper2/PAPER2_RELEASE_NOTE_v1.md`
  - `docs/paper2/PAPER2_SCIENTIFIC_SIGNOFF_v1.md`
  - `papers/paper2/figures/P2_CAPTIONS.md`
  - `papers/paper2/figures/P2_TABLE_INVENTORY.md`
- Caption draft:
  - `Known boundaries, exclusions, and non-claims for the release-backed Paper 2 manuscript. The table keeps blocked thresholds, non-causal replay, measurement and provenance exclusions, and explicit non-use statements in the main text rather than relegating them to footnotes or supplementary material. These boundaries are part of the reported result surface, not cleanup notes.`

## Items Kept Out Of The Main Text In This Pass

### Best later addition if a sixth main-text slot opens

1. `Figure 1. Study scope and frozen release flow`
   - Why later, not now:
     - strongest P1-style framing addition;
     - useful for orientation;
     - still more recoverable from prose than Figures 2-5 and Table 4 under the current cap.

2. `Table 1. Intended use, intended non-use, and truth hierarchy for Paper 2`
   - Why later, not now:
     - closest analogue to P1's truth-hierarchy table;
     - valuable, but partly covered by `Table 4` and the rebuilt discussion.

### Better kept for appendix or later journal-facing pass

- `Table 2. Analysis strata and governance-state semantics`
  - too definitional for the current five-item set;
  - more useful as support material if a journal allows an appendix or supplementary route.

- `Table 3. Frozen empirical outputs by evidence layer`
  - useful, but risks reading like an internal ledger if space is tight;
  - should be used only if a later pass explicitly wants a support-type summary.

- Synthetic recovery overview figure
  - later pass only;
  - must not crowd out provenance, governance, or non-claim material.

- Forecast plus low-confidence summary figure
  - later pass only;
  - useful after frozen exports exist, but not as a substitute for the current boundary-bearing set.

- Cohort flow and exclusion table
  - later pass only;
  - only if copied directly from frozen manifests without recalculation.

- Provenance completeness and replay-eligibility count table
  - later pass only;
  - only if all counts come directly from released outputs.

## Blocked Items Summary

| item | blocked reason | what is already possible now |
|---|---|---|
| `Figure 2` | frozen provenance artifact not repo-visible | finalize title, role, placement, caption, and design brief |
| `Figure 3` | replay-window and block-reason outputs not repo-visible | finalize title, role, placement, caption, and design brief |
| `Figure 4` | acceptance snapshot and acceptance table not repo-visible | finalize title, role, placement, caption, and design brief |
| `Figure 5` | ranking outputs and ranking report not repo-visible | finalize title, role, placement, caption, and design brief |
| `Table 4` | not blocked scientifically; only final layout/export remains open | curate table contents immediately from local docs |

## Dependencies Needed To Fully Materialize The Blocked Main-Text Set

- `treatment_provenance_manifest.json`
- `observed_treatment_replay_windows.csv`
- `ranking_block_reasons.csv`
- `paper2_acceptance_snapshot.json`
- `paper2_acceptance_table.csv`
- `ranking_stability_table.csv`
- `paper2_ranking_report.md`
- human export decision for final file formats and filenames
- final staging path for integrated figures and main-text tables

## Step Changelog

### Step 1

- Reviewed `P1` integrated figures and tables to recover their rhetorical roles.
- Confirmed that `P1` keeps scope, boundary, and limitations in the main preprint surface.

### Step 2

- Reviewed the rebuilt `P2` manuscript and mapped likely callout positions by section and sentence anchor.
- Rechecked the P2 figure inventory, production specs, captions, and submission assembly plan.

### Step 3

- Locked the minimum viable `5-item` main-text set.
- Marked which items are buildable now versus blocked by missing frozen artifacts.
- Specified later-pass items separately so the main set stays paper-like rather than memo-like.
