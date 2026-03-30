# P2 Visual QA Report

Date: `2026-03-26`
Mode: `repo-first`
Result PDF: `papers/paper2/preprint/P2_preprint_arxiv_style_v2.pdf`

## Scope

This QA pass compared the current `P2` preprint build against the validated `P1` arXiv-style reference and applied only targeted visual edits intended to improve page-level parity without changing scientific content or claim scope.

Primary reference:

- `preprints/arxiv_p1/final_pdf/P1_arxiv_v1.pdf`
- `preprints/arxiv_p1/source_bundle/P1_arxiv_v1.tex`

P2 build reviewed:

- `papers/paper2/preprint/P2_preprint_arxiv_style.pdf`

Final frozen output for this pass:

- `papers/paper2/preprint/P2_preprint_arxiv_style_v2.pdf`

## Representative Pages Compared

### P1

- title page: page `1`
- early body page: page `2`
- integrated visual page: page `13`
- late body or references page: page `9`

### P2

- title page: page `1`
- early body page: page `2`
- integrated visual page: page `9` and page `10`
- late discussion or references page: page `8`

## Comparison Findings Before Edits

### Title page

- `P1` used a centered title, two stacked author blocks, one corresponding-author line, three compact preprint lines, and a bottom disclaimer.
- `P2` had the correct title-page skeleton, but the central block read too sparsely and too much like an omission notice rather than a preprint front matter surface.

### Early body page

- `P2` already matched `P1` reasonably well in geometry, heading hierarchy, paragraph density, and abstract compactness.
- No change was justified to section hierarchy, margins, paragraph spacing, or the abstract block.

### Integrated visual pages

- `P1` integrated figures read as real in-manuscript assets with short captions and clean whitespace.
- `P2` placeholder panels were too text-heavy and looked like production notes rather than temporary figure slots.

### Late discussion or references page

- `P2` late body pages already tracked `P1` reasonably well in density and heading rhythm.
- The main residual issue was not discussion spacing but the memo-like appearance of the placeholder panels before the table section.

## Exact Changes Made

### Step 1: Title-page rebalance

- Replaced the single broad omission notice with a tighter two-line centered metadata block:
  - front-matter metadata intentionally omitted
  - corresponding-author details deferred pending confirmation
- Replaced the repo-process wording with a more P1-like three-line preprint note block:
  - preprint statement
  - observational methodological manuscript note
  - placeholder-figure staging note

### Step 2: Placeholder-panel simplification

- Rewrote the `\FigurePlaceholder` macro from a dense production-note box into a centered fixed-height figure slot.
- Removed artifact dependency lists from the visible PDF surface.
- Kept only:
  - a neutral placeholder title
  - one short scientific-role sentence
  - one boundary sentence
  - one short status line
- Increased internal placeholder box padding so the placeholders read more like empty figure panels and less like manuscript comments.

### Step 3: No further content-side tightening

- Left the abstract structure unchanged because additional changes were unlikely to improve P1 parity materially.
- Left `Table 4` content unchanged except for prior readability improvements already made in the build pass.
- Stopped after the placeholder simplification because the remaining differences are driven mostly by missing frozen figures and unresolved author metadata, not by avoidable LaTeX styling errors.

## Compile And QA Status

- build command:
  - `latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error P2_preprint_arxiv_style.tex`
- result:
  - `success`
- frozen output copied to:
  - `papers/paper2/preprint/P2_preprint_arxiv_style_v2.pdf`
- PDF profile:
  - `12` pages
  - letter paper
  - embedded Latin Modern fonts
  - `JavaScript: no`
- log status:
  - no overfull boxes
  - one residual underfull warning remains on the `Table 4` page

## Biggest Visual Differences Resolved

- The title page now has a clearer P1-like central block rather than a single omission-heavy note.
- The integrated-figure section now reads like a real preprint figure section instead of a production memo.
- Placeholder content no longer dominates the figure pages visually.
- The visual rhythm between figure heading, centered panel, and prose caption is materially closer to the P1 integrated-figures pattern.

## Remaining Differences

- `P2` still lacks true author and affiliation blocks because that metadata remains unresolved and was not invented.
- `Figures 2-5` remain placeholders rather than final release-backed visuals, so P2 cannot fully match P1's visual confidence yet.
- `Table 4` is denser than the corresponding P1 main-text tables because it carries more boundary language in one page.
- `P2` references are shorter and less fully bibliographic than the final P1 arXiv references because the reference pass remains conservative.

## Overall Judgment

The result is now `partially P1-like`.

It matches `P1` well in:

- page geometry
- typographic hierarchy
- paragraph rhythm
- end-loaded integrated-figures and main-text-tables structure
- cleaner title-page balance

It remains short of full parity because:

- confirmed front matter is still absent;
- frozen release-backed figure assets are still missing locally;
- one dense main-text boundary table must carry material that P1 spread across multiple late tables.

## Step Changelog

### Step 1

- rendered representative `P1` and `P2` pages for title, body, integrated visuals, and late pages

### Step 2

- compared title-block proportions, abstract spacing, heading hierarchy, placeholder panels, and table density

### Step 3

- simplified placeholder panels and rebalanced the title page

### Step 4

- rebuilt the PDF and froze the improved output as `P2_preprint_arxiv_style_v2.pdf`
