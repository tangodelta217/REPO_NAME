# P2 Future Public Release Requirements

Date: `2026-03-27`
Current state: `PUBLIC PREPRINT BLOCKED`

## Purpose

This note records the exact future conditions required to reopen the public-preprint path for Paper 2.

It is intentionally narrower than a journal-submission checklist.

## Condition 1: Recover The Required External Roots

The public path reopens only if the missing external freeze roots can be recovered in a contract-valid form.

Required roots:

- a valid cohort-freeze root for ranking and synthetic recovery generation;
- a valid freeze-compatible governance root for acceptance-snapshot generation;
- or, if those roots are gone, the canonical bundle source needed to regenerate them.

## Condition 2: Generate The Missing Public Artifacts

The following artifacts must exist as real outputs, not inferred substitutes:

1. `paper2_release_manifest.json`
2. `paper2_release_checksums_sha256.txt`
3. `paper2_acceptance_snapshot.json`
4. `paper2_acceptance_table.csv`
5. `paper2_threshold_note.md`
6. `treatment_provenance_manifest.json`
7. `observed_treatment_replay_windows.csv`
8. `ranking_stability_table.csv`
9. `ranking_block_reasons.csv`
10. `paper2_ranking_report.md`

## Condition 3: Replace Placeholder Visual Logic

If any figure section is retained in a future public manuscript, all main-text figure callouts must resolve to real staged assets derived from the release-backed outputs.

If no such visuals can be staged, the figure section and its callouts must be removed from the public manuscript.

Placeholder panels are not acceptable in a public preprint.

## Condition 4: Rewrite Results Around Real Public Outputs

The future public Results section must report actual staged outputs, for example:

- governance-state summaries from `paper2_acceptance_table.csv`;
- replay-eligible versus blocked window summaries from `observed_treatment_replay_windows.csv`;
- within-stratum ranking summaries from `ranking_stability_table.csv`.

Until those outputs exist, Results remains structurally underpowered for public release.

## Condition 5: Rewrite Discussion Around Findings And Limits

The future public Discussion must interpret public findings and public limits.

It must not center:

- editorial discipline;
- the rebuild process;
- the existence of manuscript scaffolding;
- internal release governance as if it were the result.

## Condition 6: Preserve The Existing Scientific Boundary

Any future public rewrite must still remain:

- observational;
- methodological;
- research-only;
- non-causal.

It must not:

- invent counts or ranking values;
- present ranking as therapeutic superiority;
- convert the manuscript into a clinical efficacy paper;
- treat internal notes as public evidence.

## Minimal Unlock Set

The smallest artifact set that unlocks a minimum public empirical surface is:

- `paper2_acceptance_snapshot.json`
- `paper2_acceptance_table.csv`
- `paper2_threshold_note.md`

The smallest artifact set that unlocks a public Paper 2 manuscript with retained replay and ranking scope is:

- `paper2_acceptance_snapshot.json`
- `paper2_acceptance_table.csv`
- `paper2_threshold_note.md`
- `treatment_provenance_manifest.json`
- `observed_treatment_replay_windows.csv`
- `ranking_stability_table.csv`
- `ranking_block_reasons.csv`
- `paper2_ranking_report.md`

## Explicit Non-Requirement At This Stage

The following are still deferred and are not the first scientific unlock condition:

- ORCID
- BMJ-specific declarations
- ethics or IRB wording
- consent wording
- Data Availability Statement
- funding statement
- competing interests wording
- PPI statement
- AI disclosure
- journal portal metadata

## Bottom Line

The public-preprint path reopens only after real external roots are recovered, real public artifacts are generated, placeholder visuals are eliminated, and the manuscript is rewritten around those actual staged outputs.

Until then, Paper 2 should remain on the internal-only companion track.
