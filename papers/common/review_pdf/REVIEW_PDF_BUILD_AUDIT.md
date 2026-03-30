# Review PDF Build Audit

## Scope

Internal preview PDF build for `P1` and `P2`.
These outputs are `INTERNAL DRAFT` and `NOT FOR EXTERNAL SUBMISSION`.

## Build date

- local preview build date: `2026-03-25 04:50:58 CET`

## Pipeline detection

- ready-made Markdown->PDF pipeline in PATH: `not found`
- ready-made HTML->PDF pipeline in PATH: `not found`
- available local PDF engine used: `xelatex`
- PDF integrity verification tool used: `pdfinfo`

## P1

### Fuentes usadas

- `papers/paper1/manuscript/P1_MASTER.md`
- `papers/paper1/manuscript/P1_ABSTRACT.md`
- `papers/paper1/manuscript/P1_TITLE_PAGE.md`
- `papers/paper1/manuscript/P1_COVER_LETTER.md`
- `papers/paper1/figures/P1_CAPTIONS.md`
- `papers/paper1/figures/P1_SUBMISSION_ASSEMBLY_PLAN.md`
- `papers/common/FINAL_LOCAL_SUBMISSION_FREEZE.md`
- `papers/common/FINAL_ASSET_STAGING_AUDIT.md`
- `papers/common/JOURNAL_TARGET_MATRIX.md`

### Pipeline usado

- generated review markdown source from current manuscript and editorial support files
- converted generated markdown to LaTeX with the local preview builder
- compiled LaTeX to PDF with `xelatex`
- verified output with `pdfinfo`

### Fallback de conversión

- `yes`
- reason: no `pandoc`, `wkhtmltopdf`, `weasyprint`, `libreoffice`, `soffice`, or browser print-to-PDF executable was found in PATH

### Archivos generados

- `papers/paper1/review_pdf/P1_review_source.md`
- `papers/paper1/review_pdf/P1_review_draft.pdf`

### Estado de build

- PDF build: `ok`
- build detail: `xelatex build succeeded`
- PDF verification: `ok`
- verification detail: `Creator:         LaTeX with hyperref
Producer:        xdvipdfmx (20220710)
CreationDate:    Wed Mar 25 04:50:58 2026 CET
Custom Metadata: no
Metadata Stream: no
Tagged:          no
UserProperties:  no
Suspects:        no
Form:            none
JavaScript:      no
Pages:           15
Encrypted:       no
Page size:       612 x 792 pts (letter)
Page rot:        0
File size:       87594 bytes
Optimized:       no
PDF version:     1.5`

### Limitaciones del preview

- Author list, affiliations, and corresponding-author details remain pending human confirmation and are intentionally omitted from this preview.
- Funding, conflict-of-interest, acknowledgements, prior-posting status, and final AI-use yes/no confirmation remain pending human confirmation.
- Repository URL, release tag, and final data/code access posture remain unresolved and are intentionally not invented in this preview.
- This preview omits the full cover letter and full submission declarations to preserve reading flow.
- No authoritative staging path or final staged visual assets are visible in the current repo state; visuals therefore appear only as pending-asset notes in the final section.
- The PDF is for internal reading only. It is not a submission-ready package and does not change the foundational, theoretical, non-validation boundary of Paper 1.

### Assets faltantes no incluidos

- `Fig 1` is not staged in the current repo-visible asset set. This preview includes no rendered visual for it. Intended caption/placeholder text: Conceptual framing of the clinical problem addressed by Paper 1. The manuscript is concerned with longitudinal structural and refractive interpretation in pediatric axial myopia under sparse follow-up, not with clinical validation or treatment recommendation.
- `Fig 2` is not staged in the current repo-visible asset set. This preview includes no rendered visual for it. Intended caption/placeholder text: Canonical deterministic state-space backbone of the model. The eye-level monthly state is defined as x_t = [L_t, C_t, N_t]^T, with axial length as the primary structural endpoint, spherical equivalent as a required secondary output, and mu_t as a slow parametric excess-growth drive.
- `Fig 3` is not staged in the current repo-visible asset set. This preview includes no rendered visual for it. Intended caption/placeholder text: Observation and control semantics of the model. Clinical observations are separated from internal state, treatment exposure enters through effective controls, and orthokeratology retains a direct optical/corneal pathway so that refractive change is not automatically interpreted as structural slowing.
- `Fig 4` is not staged in the current repo-visible asset set. This preview includes no rendered visual for it. Intended caption/placeholder text: Inference boundary and counterfactual boundary. Regimes A through D define what may be inferred under different observational conditions, while counterfactual outputs remain explicitly model-conditioned rather than causal.
- `Table 1` is not staged in the current repo-visible asset set. This preview includes no rendered visual for it. Intended caption/placeholder text: Canonical state, observations, controls, and key parameter roles used in Paper 1.
- `Table 2` is not staged in the current repo-visible asset set. This preview includes no rendered visual for it. Intended caption/placeholder text: Frozen population layer and reading rules. The v1 population layer is used as a versioned operating point for reproducible simulation and constrained inference and should not be interpreted as an external clinical norm.
- `Table 3` is not staged in the current repo-visible asset set. This preview includes no rendered visual for it. Intended caption/placeholder text: Claims boundary for Paper 1, organized by established evidence, working hypothesis, design decision, and speculation.
- `Table 4` is not staged in the current repo-visible asset set. This preview includes no rendered visual for it. Intended caption/placeholder text: Limitations and falsifiers of the Paper 1 framework. These items delimit the scope of the manuscript and state which future empirical findings would count against the adequacy of the present formulation.

## P2

### Fuentes usadas

- `papers/paper2/manuscript/P2_MASTER.md`
- `papers/paper2/manuscript/P2_ABSTRACT.md`
- `papers/paper2/manuscript/P2_TITLE_PAGE.md`
- `papers/paper2/manuscript/P2_COVER_LETTER.md`
- `papers/paper2/figures/P2_CAPTIONS.md`
- `papers/paper2/figures/P2_SUBMISSION_ASSEMBLY_PLAN.md`
- `papers/common/FINAL_LOCAL_SUBMISSION_FREEZE.md`
- `papers/common/FINAL_ASSET_STAGING_AUDIT.md`
- `papers/common/JOURNAL_TARGET_MATRIX.md`

### Pipeline usado

- generated review markdown source from current manuscript and editorial support files
- converted generated markdown to LaTeX with the local preview builder
- compiled LaTeX to PDF with `xelatex`
- verified output with `pdfinfo`

### Fallback de conversión

- `yes`
- reason: no `pandoc`, `wkhtmltopdf`, `weasyprint`, `libreoffice`, `soffice`, or browser print-to-PDF executable was found in PATH

### Archivos generados

- `papers/paper2/review_pdf/P2_review_source.md`
- `papers/paper2/review_pdf/P2_review_draft.pdf`

### Estado de build

- PDF build: `ok`
- build detail: `xelatex build succeeded`
- PDF verification: `ok`
- verification detail: `Creator:         LaTeX with hyperref
Producer:        xdvipdfmx (20220710)
CreationDate:    Wed Mar 25 04:50:59 2026 CET
Custom Metadata: no
Metadata Stream: no
Tagged:          no
UserProperties:  no
Suspects:        no
Form:            none
JavaScript:      no
Pages:           12
Encrypted:       no
Page size:       612 x 792 pts (letter)
Page rot:        0
File size:       60410 bytes
Optimized:       no
PDF version:     1.5`

### Limitaciones del preview

- Final BMJ article-type label, author list, affiliations, corresponding-author details, funding, and conflict-of-interest statements remain pending human confirmation.
- Institutionally accurate ethics, waiver, consent, and governance wording remain pending human confirmation and are intentionally not invented in this preview.
- Repository or archive details, release identifier, final data/code access pathway, AI-use confirmation, prior-posting status, and acknowledgements remain unresolved and are intentionally not invented in this preview.
- This preview omits the full cover letter and full submission declarations to preserve reading flow.
- No authoritative staging path or final staged visual assets are visible in the current repo state; visuals therefore appear only as pending-asset notes in the final section.
- The current BMJ main-text `5-item` lock still requires human confirmation. This preview follows the recommended set in the current assembly plan and preserves the empirical, research-only, non-causal boundary of Paper 2.

### Assets faltantes no incluidos

- `Figure 2` is not staged in the current repo-visible asset set. This preview includes no rendered visual for it. Intended caption/placeholder text: Treatment-provenance episode construction from frozen cohort inputs, including treatment class, adherence evidence, switching metadata, washout status, contamination status, and provenance-completeness flags. The figure should show that provenance determines replay eligibility and interpretability.
- `Figure 3` is not staged in the current repo-visible asset set. This preview includes no rendered visual for it. Intended caption/placeholder text: Deterministic replay-window construction by patient, eye, and horizon, together with replay-eligibility states and representative block reasons. Blocked and unevaluable windows should remain visible as part of the reported result surface.
- `Figure 4` is not staged in the current repo-visible asset set. This preview includes no rendered visual for it. Intended caption/placeholder text: Summary of evaluable, blocked, empty, not-run, and insufficient-evidence states across the frozen Paper 2 matrix. Any visualization should preserve the original governance-state categories rather than compress them into binary success language.
- `Figure 5` is not staged in the current repo-visible asset set. This preview includes no rendered visual for it. Intended caption/placeholder text: Ranking stability outputs across supported strata, shown together with explicit block reasons and caveat channels such as confounding sensitivity and prior-dominated signal. The figure should communicate bounded interpretability under replay-eligible windows.
- `Table 4` is not staged in the current repo-visible asset set. This preview includes no rendered visual for it. Intended caption/placeholder text: Explicit summary of the main exclusions and interpretation limits of the release-backed paper, including blocked thresholds, non-causal replay, `mixed_unharmonized` exclusions, and the absence of clinical-readiness or external-transportability claims.
