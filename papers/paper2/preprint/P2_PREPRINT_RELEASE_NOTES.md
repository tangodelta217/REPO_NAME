# P2 Preprint Release Notes

Date: `2026-03-26`
Status: `preprint-surface cleanup pass complete`

## Purpose

This note records the final preprint-cleanup pass for `Paper 2`.

The goal of this pass was to keep the visible manuscript surface clean, public-facing, and preprint-safe while explicitly deferring journal-specific metadata and declarations to a later confirmed submission pass.

## Visible-Surface Audit

The current preprint surface was checked for internal workflow residue, including:

- `COMPANION_DRAFT`
- `NOT_FOR_POSTING`
- `PUBLICATION_FIELDS_PENDING`
- `NEEDS_HUMAN_INPUT`
- title-page workflow labels
- figure-page status language that read like production notes

Result:

- none of the prohibited internal-review labels remain on the visible manuscript surface;
- title-page workflow wording was reduced to neutral preprint-safe language;
- integrated-figure panels were simplified so they read as reserved figure slots rather than build-log commentary.

## Intentionally Deferred To A Later Journal-Facing Pass

The following items are intentionally not finalized in this preprint release:

- ORCID
- ethics or IRB wording
- consent wording
- governance declarations
- Data Availability Statement
- funding statement
- competing interests
- PPI statement
- AI disclosure
- journal portal metadata

These items remain deferred because the current repo-visible materials do not support a final, confirmed public statement for them in the preprint surface.

## Additional Deferred Front-Matter Item

- author, affiliation, and corresponding-author metadata remain absent from the current preprint PDF because no confirmed final front matter is available in the repo-visible source layer for public release use

## Remaining Release Blockers

Two issues still block a fully clean public preprint release:

1. confirmed author, affiliation, and corresponding-author metadata are still missing from the repo-visible source layer
2. final release-backed figure assets for `Figures 2-5` are not yet staged locally, so the integrated-figure section still uses reserved figure panels

These are release blockers, not reasons to invent metadata or unsupported visual content.

## Step Changelog

### Step 1

- audited the current visible preprint surface for workflow residue and placeholder-heavy wording

### Step 2

- neutralized title-page wording
- simplified integrated-figure placeholder language
- removed avoidable workflow phrasing from the visible manuscript surface

### Step 3

- recorded the intentionally deferred journal-facing items in this release note
