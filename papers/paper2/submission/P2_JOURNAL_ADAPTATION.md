# P2 Journal Adaptation

## Operational source

- Primary source used: `papers/common/research/JOURNAL_TARGETING_DR_v1.md`
- Paper-specific transfer input used: `papers/paper2/submission/P2_JOURNAL_ADAPTATION_INPUT.md`

This note is editorial only.
It does not change the scientific boundary of Paper 2.

## Decision record

- Paper: `Paper 2`
- Current paper identity: `empirical / research-only / observational / model-conditioned`
- Primary target journal: `BMJ Open Ophthalmology`
- Backup journal: `BMC Ophthalmology`

## Primary target: BMJ Open Ophthalmology

### Fit summary

- Strong primary fit if Paper 2 is kept explicitly empirical, research-only, observational, and non-causal.
- Main fit advantage: clear constraints for abstract, main-text length, and total figures/tables.
- Main risk: the manuscript can be pulled into comparative-effectiveness or causal framing if replay/ranking language is not tightly controlled.

### Journal constraints to carry into submission

- Article type: `not clearly specified` in the imported memo; use `Original research / Research article` as the recommended working label until final author-site confirmation
- Abstract format: `Structured; <=300 words`
- Word limit: `4,000 words`
- Figure/table limit: `Total 5 figures/tables`
- Supplementary policy: `not clearly specified`
- Open-access note: open access; APC stated in the imported memo source
- Data/code policy:
  - research articles must contain a `Data Availability Statement`
  - BMJ data-sharing policy is the governing policy layer referenced by the memo
- AI disclosure note:
  - AI technologies will not be accepted as authors
  - manuscript and cover-letter wording should remain aligned with [AI_USE_DISCLOSURE.md](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/papers/common/AI_USE_DISCLOSURE.md)

### Title adaptation notes

- Keep at least one disambiguating token such as `observational`, `model-conditioned`, `provenance`, or `release-backed`.
- Keep `ranking stability` if needed, but never in a way that reads as `best treatment`.
- Avoid `treatment effect`, `comparative effectiveness`, `superiority`, `validated for care`, or `clinical deployment`.

### Abstract adaptation notes

- Convert the base abstract into `Background / Methods / Results / Conclusions`.
- In `Methods`, state explicitly that the paper is observational and model-conditioned and does not support causal inference.
- In `Results`, report only frozen release-backed evidence layers and visible blocked/unapproved states; do not add numerics unless copied directly from frozen artifacts.
- In `Conclusions`, emphasize reporting, provenance, governance, and audit utility rather than clinical utility.

### Section-level adaptation notes

#### Introduction

- Frame the problem as empirical reporting under provenance ambiguity and observational constraints.
- Define the failure mode being prevented: overclaim when replay, ranking, and blocked conditions are collapsed into a single claim surface.

#### Methods

- Keep treatment provenance, replay windows, frozen cohort analysis, and ranking stability defined as release-backed and model-conditioned.
- State clearly why the design does not identify causal treatment effects.
- Preserve the distinction between observational support, synthetic recovery, and engineering/audit evidence.

#### Results

- Given the `4,000-word` and `5-figure/table` cap, keep the results surface disciplined and prioritized.
- Keep blocked, empty, not-run, and insufficient-evidence states visible.
- Do not translate ranking stability into therapeutic superiority or replay into effect estimation.

#### Discussion

- Center the value of the paper on transparency, governance, and bounded interpretation.
- Keep future validation planning visible as future work, not as completed readiness.
- Keep applicability and non-use explicit in the main text.

#### Limitations

- Prioritize the limits that block causal interpretation and transportability.
- Keep observational confounding, provenance incompleteness, device/stratum dependence, and release-bounded support visible.
- Because supplementary policy is `not clearly specified` in the imported memo, do not rely on supplement-only caveats to carry the causal boundary.

### Reviewer expectation forecast

- Predictable positive reaction: clear transparency posture, explicit endpoint hierarchy, and explicit provenance / governance logic.
- Predictable objections:
  - requests for causal framing or propensity-style analysis
  - requests for clinical recommendations
  - requests to generalize beyond the frozen release
- Manuscript-safe response posture:
  - replay is an observational consistency audit under model-conditioned assumptions
  - ranking stability is a bounded evidence layer, not therapeutic superiority
  - applicability is methodological and research-facing, not care-facing

### Submission-risk traps

- `Causal-comparative reframing`: replay windows misread as treatment-effect estimation.
- `Best-treatment drift`: ranking stability misread as therapeutic superiority.
- `Evidence-layer confusion`: observational support, synthetic recovery, and model-conditioned outputs rhetorically collapsed into one evidentiary object.
- `Data-policy mismatch`: weak or underspecified Data Availability Statement relative to BMJ expectations.

## Backup target: BMC Ophthalmology

### Fit summary

- Strong backup for an empirical computational-method manuscript, provided the non-causal and non-readiness boundary remains explicit.
- Additional backup advantage: the imported memo notes optional Software/Database article-type pathways for distinct future artifact-centered manuscripts, though not as a reason to reframe Paper 2 itself.

### Journal constraints to carry into backup submission

- Article type: `Research article`
- Abstract format: `Structured; <=350 words`
- Word limit: `not clearly specified`
- Figure/table limits: `not clearly specified`
- Supplementary policy: additional files supported, including large tables/datasets; general guidance states per-file size constraints
- Open-access note: open access
- Data/code policy: explicit `Availability of data and materials`; strong encouragement toward repository deposition where applicable
- AI disclosure note: LLMs are not authors; use should be documented in Methods or suitable alternative

### Backup adaptation deltas

- Expand the structured abstract to the BMC format without increasing claim strength.
- Keep Methods and Results very explicit about blocked states, provenance quality, and non-causal interpretation.
- If reviewers or editors push toward comparative-effectiveness framing, treat that as a fit risk rather than conceding the frame.
- Use the availability statement and supporting files strategically, but do not hide boundary-critical caveats in additional files only.

### Backup reviewer expectation forecast

- Likely emphasis on clear Methods/Results and transparency.
- Likely risk: therapeutic or clinical interpretation pressure if `ranking` language is underqualified.
- Required response posture: keep `observational`, `model-conditioned`, `research-only`, and `non-use` wording explicit in title, abstract, cover letter, and discussion.

### Backup submission-risk traps

- Downplaying blocked or insufficient-evidence states to make the paper look cleaner.
- Weak data/code availability plan.

## Hard no-go phrasings

Avoid wording that implies:

- `causal effect`
- `treatment effect`
- `caused reduction`
- `comparative effectiveness`
- `superior treatment`
- `best treatment`
- `ranking of efficacy`
- `clinical recommendation`
- `validated for clinical use`
- `ready for deployment`
- `approved thresholds`

## Boundary reminders

- Paper 2 remains empirical, research-only, observational, and model-conditioned.
- Observed-treatment replay is not causal inference.
- Ranking stability is not therapeutic superiority.
- The paper is not a definitive comparator of myopia-control strategies.
- Do not imply generalization beyond the frozen cohort / release context.
- Keep `AL` primary and `SE` secondary when outcomes are named explicitly.
- Align AI wording with [AI_USE_DISCLOSURE.md](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/papers/common/AI_USE_DISCLOSURE.md).
- Align tone and citation posture with [REFERENCE_POLICY.md](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/papers/common/REFERENCE_POLICY.md).
