# P1 Visual Editorial Decision v1

## Purpose

Freeze the publication-ready visual system for `P1` point 6.

## Evidence Established

- `P1_v2` now has one active figure source set under `figures/p1_v2/`.
- The figure set is conceptual and governance-aware, not empirical.
- The table set serves three distinct editorial roles:
  - truth hierarchy
  - falsifiers and limitations
  - availability and companion boundary

## Working Hypothesis

- Visual consistency matters more than aggressive redesign for this paper.
- The right end-state is a small, coherent system that reads like a scientific manuscript, not like an internal repo dashboard.

## Design Decision

### Final Visual System

- vector-first output for all line-art figures
- warm off-white page field, dark blue structural stroke, green conceptual accent, ochre boundary accent
- serif titles and subtitles, sans-serif panel text
- consistent stroke weight around `2.0-2.3`
- panel-tag system `A/B/C/...` across all figures
- short footer boundary note in every figure rather than overloaded box text

### Naming Convention

- figures: `P1_v2_FigNN_<Short_Name>.svg`
- table source assets: `P1_v2_TableNN_<Short_Name>.md`
- figure upload assets remain the SVG exports
- tables remain manuscript-embedded surfaces even when a source markdown file exists

### Table-Type Separation

- `Table 1` = conceptual truth hierarchy / claim boundary
- `Table 2` = scientific falsifier / limitation surface
- `Table 3` = availability / companion / non-claim posture

### Caption Rules

- first sentence: what the figure or table shows
- second sentence: the key interpretive boundary
- keep captions concise and publication-facing
- no internal file names, contract labels, or test names unless unavoidable for auditability
- no validation, clinical-readiness, or public-release overclaim

### What Is Intentionally Not Changed

- no equations
- no proofs
- no bibliography
- no new scientific claims
- no change to the claim boundary
- no change to availability honesty or blocked-claim posture

## Speculation

- A later venue-specific layout step may choose exact placement or export format variants, but the frozen visual wording, asset names, and figure/table roles should remain unchanged.
