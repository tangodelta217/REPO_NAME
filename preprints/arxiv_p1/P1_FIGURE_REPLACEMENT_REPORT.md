# P1 Figure Replacement Report

Scope: `docs-and-packaging only`, `radical-figure-replacement only`, `science-preserving`.

## Purpose

This report records which visual artifacts were removed from `P1`, why they were replaced, and what new artifact now carries the same scientific meaning more legibly.

## Figure 1

- Removed artifact:
  - the previous `Fig. 1` 2x2 card grid with short prose inside each card
- Why it was replaced:
  - it still read like compressed caption text;
  - the four cards did not produce a strong visual sequence;
  - the change from the earlier version was too subtle to register at a glance
- Replacement:
  - one horizontal four-block scheme;
  - one reading-rule band below;
  - no block carries more than two short lines

## Figure 3

- Removed artifact:
  - the previous `Fig. 3` 2x2 semantic matrix
- Why it was replaced:
  - it forced `state`, `observation`, `control`, and `ortho-k branch` onto one crowded surface;
  - even after earlier simplification it still read as a dense box diagram;
  - the visual hierarchy was weak and the meaning was not separable at a glance
- Replacement:
  - two separate integrated assets inside `Figure 3`;
  - `3A`: `Internal state` versus `Observation layer`
  - `3B`: `Control layer` plus `Ortho-k branch`
  - each subpanel has one short reading-rule band

## Figure 4

- Removed artifact:
  - the previous `Fig. 4` TikZ regime-card diagram
- Why it was replaced:
  - the content was inherently tabular rather than diagrammatic;
  - converting phrases into cards did not improve legibility;
  - this was the clearest case where a figure-type artifact was the wrong medium
- Replacement:
  - `Figure 4` now renders as a native main-text table with columns:
    - `Regime`
    - `Minimum data`
    - `Can support`
    - `Must not claim`
  - no standalone `Fig. 4` PDF remains in the source bundle

## Scientific Boundary

- No mathematical content was changed.
- No claims boundary was changed.
- No caption substance was expanded.
- No new scientific content was introduced.

## Visual Outcome

- `Fig. 1` is now visibly different at first glance.
- `Fig. 3` is now visibly different at first glance.
- `Figure 4` is no longer a diagram at all; it is now a table, which is the intended radical replacement.
