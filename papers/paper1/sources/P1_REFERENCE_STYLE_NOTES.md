# P1 Reference Style Notes

## Purpose

Freeze the bibliographic route used by the hardened live `P1_v2` manuscript.

## Active route

- The live manuscript uses inline `\cite{...}` commands plus an explicit `thebibliography` block in `papers/paper1/p1_v2/sections/13_references.tex`.
- The canonical machine-readable reference spine is `papers/paper1/sources/P1_REFERENCES_MASTER.bib`.
- The resolved metadata ledger is `papers/paper1/sources/P1_REFERENCES_RESOLVED_v1.json`.

This split is intentional:

- `thebibliography` keeps the active manuscript and arXiv bundle stable under plain `pdflatex`;
- the `.bib` file remains the canonical editorial source for reuse in later journal-specific workflows.

## What is complete in this pass

- only externally cited sources appear in the numbered bibliography;
- all live bibliography entries carry verified author, title, venue, year, volume, issue, and page/article-number metadata when available;
- DOI fields are present only when verified from primary metadata sources;
- repo/internal governance documents remain outside the numbered reference list.

## What remains intentionally out of scope

- venue-specific abbreviation rules beyond the conservative journal strings used in the live source;
- adding PMIDs, PMCIDs, or URLs unless they are needed by a downstream submission workflow;
- carrying uncited legacy spine items into the live bibliography.

## Editorial cautions

- Do not use IMI or instrumentation references as validation badges for the repo.
- Do not let bibliography normalization upgrade design decisions into established external evidence.
- Do not convert repo artifacts into numbered references.
- Keep the live bibliography subordinate to `papers/common/REFERENCE_POLICY.md`.

## Current status

- bibliography hardening for the live `P1_v2` manuscript: `complete`
- unresolved citation metadata for live manuscript entries: `0`
