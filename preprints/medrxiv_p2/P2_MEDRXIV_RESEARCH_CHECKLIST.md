# P2 medRxiv Research Checklist

## Scope

Repo-local reporting checklist for the public `P2` medRxiv-facing manuscript.

Primary reporting frames:

- `STROBE`
- `RECORD`

Partial lens only:

- `TRIPOD / TRIPOD+AI` for outcome definition, applicability, and limitation framing only

## Page-Mapping Basis

- Source manuscript: `preprints/medrxiv_p2/P2_MEDRXIV_MAIN.md`
- Repo-local page map basis: temporary PDF export generated on `2026-03-26` from the current manuscript text
- Content pages used for mapping: `1-6`
- Note: the temporary export produced a trailing blank page; it is ignored in this checklist
- Note: page numbers may shift slightly after final author metadata or figure/table placement, but the current map reflects the real preprint-facing manuscript order now in repo

## STROBE / RECORD Mapping

| framework area | manuscript location | page(s) | note |
|---|---|---|---|
| title, article type, and non-clinical framing | title; `Article Type`; `Preprint Notice`; `Non-Clinical Use Notice` | `1` | public article type and non-use are explicit |
| structured abstract | `Abstract` | `1-2` | background, methods, results, and conclusions are structured |
| background and rationale | `Introduction` | `2` | frames the paper as observational methodological evaluation rather than causal or deployment work |
| objectives / claims boundary | `Introduction` | `2` | explicit non-causal, non-superiority, non-deployment boundary |
| study design | `Study Design and Reporting Frame` | `3` | observational, research-only, release-backed design is explicit |
| data source and setting | `Data Source, Release Freeze, and Analytic Scope` | `3` | frozen release package and analytic scope are explicit |
| participants / reporting unit / cohort definition | `Data Source, Release Freeze, and Analytic Scope` | `3` | eye-series reporting unit and freeze-defined analytic surface are explicit |
| exposures / provenance variables | `Episode Construction and Provenance Ontology` | `3` | treatment class, switching, adherence, washout, contamination, device family, and cycloplegia are explicit |
| outcome definitions | `Endpoints and Bounded Ranking Outputs` | `4` | axial length primary; spherical equivalent secondary; ranking bounded |
| measurement and data-source context | `Episode Construction and Provenance Ontology`; `Sensitivity Analyses` | `3-4` | provenance, device lineage, and cycloplegia remain visible |
| bias / confounding / interpretation boundary | `Episode Construction and Provenance Ontology`; `Endpoints and Bounded Ranking Outputs`; `Discussion` | `3-5` | confounding is not solved; ranking remains model-conditioned |
| quantitative methods / replay construction | `Replay-Window Construction and Operational States` | `3-4` | deterministic replay-window construction and operational-state handling are explicit |
| sensitivity analyses | `Sensitivity Analyses` | `4` | same-device and harmonized-device separation is retained |
| ethics, consent, governance | `Ethics, Consent, Governance, and Trial-Registration Position` | `4` | visible ethics and governance block inserted; exact route still needs human confirmation |
| patient and public involvement | `Patient and Public Involvement Statement` | `4` | explicit statement placeholder is present |
| results / descriptive reporting surface | `Results` and subsections | `5` | bounded reporting surface, replay eligibility, and blocked states are explicit |
| key results | `Frozen Reporting Surface and Cohort Scope`; `Provenance-Aware Replay Eligibility`; `Operational States and Endpoints`; `Model-Conditioned Ranking Within Replay-Eligible Windows` | `5` | results remain stratum-specific and bounded |
| limitations and interpretation | `Discussion` | `5` | observational, confounding-sensitive, and non-deployment limitations are explicit |
| data availability | `Data Availability Statement` | `6` | visible statement block inserted; exact access route still needs human confirmation |
| funding | `Funding Statement` | `6` | visible statement block inserted |
| competing interests | `Competing Interests Statement` | `6` | visible statement block inserted |
| AI disclosure | `AI Use Disclosure` | `6` | visible statement block inserted |
| references | `References` | `6` | public methodological references cleaned and normalized locally |

## Current Use Rule

This checklist supports a public preprint-facing manuscript that is observational, methodological, research-only, and science-preserving.
It must not be used to upgrade the paper into a causal-treatment, comparative-effectiveness, or clinical-deployment manuscript.
