# P2 Final Audit

Date: `2026-03-26`

## Scope

Audit target:

- [P2_PREPRINT_MASTER_v2.md](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/papers/paper2/manuscript/P2_PREPRINT_MASTER_v2.md)
- [P2_preprint_arxiv_style.pdf](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/papers/paper2/preprint/P2_preprint_arxiv_style.pdf)
- [PAPER2_SCIENTIFIC_SIGNOFF_v1.md](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/docs/paper2/PAPER2_SCIENTIFIC_SIGNOFF_v1.md)
- [PAPER2_EVIDENCE_LEDGER_v1.md](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/docs/paper2/PAPER2_EVIDENCE_LEDGER_v1.md)
- [PAPER2_CLAIMS_BOUNDARY_v1.md](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/docs/paper2/PAPER2_CLAIMS_BOUNDARY_v1.md)
- [PAPER2_REPORTING_CHECKLIST_v1.md](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/docs/paper2/PAPER2_REPORTING_CHECKLIST_v1.md)

Audit stance: hostile but fair.

## Bottom Line

Judgment: `FAIL for release as a final public preprint artifact`

Reason:

- I did not find fabricated cohort counts, ranking metrics, thresholds, ethics claims, funding claims, or other silently invented release-backed numerics.
- I did not find hidden causal promotion or efficacy promotion. Ranking language remains model-conditioned, replay-qualified, and explicitly non-causal in the abstract, methods, results, and discussion.
- The remaining release risk is packaging, not science drift: the PDF still lacks confirmed author metadata and still ships Figures 2-5 as explicit placeholder panels rather than actual release-backed visuals.

## What I Checked

### Fabricated counts and unsupported numerics

Result: none found.

Observed manuscript numerics were limited to:

- released horizons at `12`, `24`, and `36` months;
- bibliographic years and PMIDs;
- section numbering.

I did not find manuscript claims that invent cohort flow, sample size, ranking magnitude, threshold value, or governance counts outside frozen release-backed language.

### Efficacy, causal, and safety overclaim

Result: no prohibited claim found.

The manuscript repeatedly keeps the boundary explicit:

- [P2_PREPRINT_MASTER_v2.md:13](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/papers/paper2/manuscript/P2_PREPRINT_MASTER_v2.md#L13) rejects causal treatment effects, therapeutic superiority, threshold approval, and clinical readiness.
- [P2_PREPRINT_MASTER_v2.md:31](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/papers/paper2/manuscript/P2_PREPRINT_MASTER_v2.md#L31) states replay is non-causal and ranking is bounded.
- [P2_PREPRINT_MASTER_v2.md:85](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/papers/paper2/manuscript/P2_PREPRINT_MASTER_v2.md#L85) keeps ranking as a model-conditioned evidence layer rather than a best-treatment claim.
- [P2_PREPRINT_MASTER_v2.md:121](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/papers/paper2/manuscript/P2_PREPRINT_MASTER_v2.md#L121) restates non-causal and non-superiority limitations.
- [P2_PREPRINT_MASTER_v2.md:127](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/papers/paper2/manuscript/P2_PREPRINT_MASTER_v2.md#L127) keeps future care-facing or transportability claims outside the current evidence boundary.

### Visual preprint cleanliness

Result: improved, but still not final-release clean.

The PDF is now materially cleaner than the earlier build:

- no internal-review labels remain on the visible surface;
- the title page is neutral and preprint-safe;
- the placeholder wording is less workflow-like than before.

But two visible release defects remain:

- there is still no author, affiliation, or corresponding-author block on the title page;
- Figures 2-5 still present as placeholder panels rather than actual figures.

## Must-Fix

1. Restore confirmed author, affiliation, and corresponding-author metadata before public release.
   Evidence:
   [P2_preprint_arxiv_style.tex:41](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/papers/paper2/preprint/P2_preprint_arxiv_style.tex#L41) through [P2_preprint_arxiv_style.tex:51](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/papers/paper2/preprint/P2_preprint_arxiv_style.tex#L51) show a title page with no author block at all.
   Why this is must-fix:
   a public preprint without confirmed visible authorship is not release-ready, even if journal metadata is deferred.

2. Replace placeholder panels for Figures 2-5 with actual release-backed figures, or remove the figure section from the release PDF until those assets exist.
   Evidence:
   [P2_preprint_arxiv_style.tex:221](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/papers/paper2/preprint/P2_preprint_arxiv_style.tex#L221) through [P2_preprint_arxiv_style.tex:235](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/papers/paper2/preprint/P2_preprint_arxiv_style.tex#L235) still render explicit placeholder figures, and the PDF visibly says `Release-backed figure unavailable in this checkout`.
   Why this is must-fix:
   as shipped, the integrated-figures section still reads as an incomplete release package rather than a final preprint artifact.

## Nice-To-Fix

1. Revisit the title phrase `Operational Safety` in the main title.
   Evidence:
   [P2_PREPRINT_MASTER_v2.md:1](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/papers/paper2/manuscript/P2_PREPRINT_MASTER_v2.md#L1)
   Why:
   I do not read it as an actual forbidden safety claim in context, but a hostile external reader could misread it as stronger than the manuscript’s reporting-only posture.

2. Tighten the reference-list typography.
   Evidence:
   the PDF still shows an awkward wrap in reference 15 and one residual underfull `\hbox` from the main-text table page.
   Why:
   this is cosmetic rather than scientific, but it is the main remaining typesetting defect after the release cleanup.

## Small Safe Fixes Applied In This Audit Pass

I applied only low-risk presentation edits and rebuilt the PDF:

1. removed the title-page phrase that framed the preprint against a journal-submission package;
2. softened placeholder language so figure panels read less like build-log commentary;
3. changed `operationally safe observational reporting` to `conservative observational reporting` in the future-boundary sentence;
4. rebuilt [P2_preprint_arxiv_style.pdf](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/papers/paper2/preprint/P2_preprint_arxiv_style.pdf) and synced [P2_preprint_arxiv_style_v2.pdf](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/papers/paper2/preprint/P2_preprint_arxiv_style_v2.pdf).

These edits were presentation-only and science-preserving.

## Recommended Final Filename

`P2_preprint_release_v1.pdf`

Reason:

- it reads as a release artifact rather than an intermediate styling file;
- it avoids `_style` and `_v2` language that looks internal;
- it leaves room for later journal-facing derivatives without overwriting the preprint build lineage.

## Validation

- `latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error P2_preprint_arxiv_style.tex`
- `python -m pip install -e .`
- `pytest`

Result:

- PDF rebuilt successfully to 12 pages;
- `194 passed`, `5 warnings`;
- warnings are legacy-bootstrap deprecation warnings already known in the repo;
- one residual underfull `\hbox` remains on the table page and is cosmetic.
