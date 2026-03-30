# P2 Minimal Release Requirements

Date: `2026-03-27`

## Purpose

This file defines the smallest credible set of public artifacts and manuscript changes needed to unlock a genuine public preprint for `Paper 2`.

It is intentionally narrower than the current full internal figure plan.

## Exact Minimal Files Still Missing

### A. Public frozen release backbone

These files are the minimum public audit trail:

1. `paper2_release_manifest.json`
2. `paper2_release_checksums_sha256.txt`
3. `paper2_acceptance_snapshot.json`
4. `paper2_acceptance_table.csv`
5. `paper2_threshold_note.md`

Without these, there is no public release-backed surface for governance-state reporting.

### B. Public replay and provenance evidence

Because the paper is explicitly about provenance-aware replay windows, the following are minimally required unless that scope is removed from the public manuscript:

6. `treatment_provenance_manifest.json`
7. `observed_treatment_replay_windows.csv`

Without these, the manuscript cannot publicly support its provenance and replay-window claims beyond conceptual description.

### C. Public ranking evidence

Because the title and manuscript center ranking stability, the following are minimally required unless ranking is removed from the public manuscript:

8. `ranking_stability_table.csv`
9. `ranking_block_reasons.csv`
10. `paper2_ranking_report.md`

Without these, ranking remains a promised but unstaged claim layer.

## Minimal Visual Requirements

At least one of these two routes must be taken:

### Route 1: Keep figures

Stage real exported main-text figure files derived from the public artifacts above.

Minimum acceptable figure set:

- one real replay/provenance figure
- one real governance or ranking figure

No placeholder figure panel may remain.

### Route 2: Drop figures

If no public figures can be staged, remove all figure callouts and do not ship any placeholder figure section.

If this route is used, the manuscript must still contain:

- at least one real main-text empirical table copied directly from the staged artifacts
- a Results section that reports those public values directly

## Minimal Manuscript Requirements

1. Rewrite `Results` so at least one subsection reports actual public empirical content from staged artifacts.
   Acceptable examples:
   - governance-state counts or cell summaries from `paper2_acceptance_table.csv`
   - replay-eligible versus blocked surface summaries from `observed_treatment_replay_windows.csv`
   - within-stratum ranking summaries from `ranking_stability_table.csv`

2. Remove any main claim that depends only on:
   - sign-off
   - release note
   - evidence ledger
   - claims boundary
   - reporting checklist
   - source maps

Those files may remain as internal provenance notes, but not as the primary public evidential basis for Results.

3. Rewrite `Discussion` so it interprets public findings and limits rather than the manuscript rebuild.

4. Remove all placeholder or future-tense visual promises from the visible manuscript surface.

## Smallest Credible Public Path

The smallest credible path is:

1. stage the public frozen release backbone files;
2. stage the public replay and ranking outputs;
3. build either:
   - one real governance/replay figure plus one real empirical table, or
   - one real empirical table only and no figure section at all;
4. rewrite `Results` around those public outputs;
5. rewrite `Discussion` around those public findings and limitations;
6. only then build the public PDF.

## What Is Not Required For Unlock

These are not the first scientific blockers and do not need to be solved before the core evidence layer is staged:

- ORCID
- funding statement
- competing interests wording
- ethics/IRB wording
- journal portal metadata
- BMJ-specific declarations

They matter for posting or later submission, but they are not the primary reason the current public-preprint release is blocked.
