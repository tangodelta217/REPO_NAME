# P1 Journal Adaptation

## Operational source

- Primary source used: `papers/common/research/JOURNAL_TARGETING_DR_v1.md`
- Paper-specific transfer input used: `papers/paper1/submission/P1_JOURNAL_ADAPTATION_INPUT.md`

This note is editorial only.
It does not change the scientific boundary of Paper 1.

## Decision record

- Paper: `Paper 1`
- Current paper identity: `foundational / theoretical / scientific specification`
- Primary target journal: `Vision Research`
- Backup journal: `BMC Ophthalmology`

## Primary target: Vision Research

### Fit summary

- Best scope fit for Paper 1 if the manuscript is presented as a theoretical/computational analysis and scientific specification rather than as a clinical validation paper.
- Main fit advantage: explicit scope support for theoretical and computational analyses.
- Main risk: if the manuscript reads like a methods/tool paper, the journal's published warning about methods papers and real-data validation can create an avoidable expectation mismatch.

### Journal constraints to carry into submission

- Article type: `Research article`
- Abstract format: `Unstructured; <=250 words; no subheadings`
- Word limit: `not clearly specified`
- Figure/table limits: `not clearly specified`
- Supplementary policy: supplementary material supported/encouraged; must be relevant and submitted with the manuscript
- Open-access note: supports open access; open archive
- Data/code policy:
  - Elsevier Option C research-data posture applies
  - deposit and cite/link dataset or explain why data cannot be shared
  - research data is defined broadly enough to include code, models, algorithms, and protocols
- AI disclosure note:
  - `Declaration of generative AI use` required
  - AI tools cannot be authors
  - disclosure statement goes before references
  - no AI-generated or AI-altered manuscript images/artwork under the cited policy

### Title adaptation notes

- Keep the title reading like a theory/computation paper, not like a clinical product or prediction study.
- Prefer tokens such as `deterministic`, `state-space`, `specification`, `pediatric axial myopia`, and `model-conditioned`.
- Avoid tokens such as `validated`, `decision support`, `clinical tool`, `predicts progression in clinic`, or `therapeutic ranking`.

### Abstract adaptation notes

- Convert the current base abstract to a single unstructured paragraph at `<=250` words.
- Keep the sequence: clinical problem -> foundational contribution -> canonical state and semantics -> claim boundary.
- State explicitly that the manuscript does not report clinical validation, causal treatment effects, or readiness for care.
- Do not use abstract space for journal-style performance framing or validation-sounding rhetoric.

### Section-level adaptation notes

#### Introduction

- Frame Paper 1 as a vision-science / ocular-growth specification problem.
- Define `digital twin` conservatively as a research-facing mechanistic framework, not as a clinical device.
- Keep intended non-use visible early.

#### Canonical specification sections

- Treat the state-space definition, observation/control semantics, operating point, and A/B/C/D boundary as the core contribution.
- Keep `AL` primary, `SE` secondary, `x_t = [L_t, C_t, N_t]^T`, `mu_t`, `beta_C`, `beta_N`, and `model-conditioned` counterfactual semantics unchanged.
- Do not refactor these sections into a validation-study `Methods / Results` narrative unless a later journal-specific pass makes only heading-level changes.

#### Claims boundary and limitations

- Keep the truth hierarchy explicit: `evidence established`, `working hypothesis`, `design decision`, `speculation`.
- Keep the non-validation status early and visible inside limitations.
- Keep transportability, measurement dependency, and falsifiers as conceptual boundaries, not as implementation bugs.

#### Discussion

- Emphasize what the manuscript specifies and freezes for later work.
- Do not imply that later empirical validation has already happened.
- Keep the discussion framed as disciplined scientific positioning rather than translational promise.

### Reviewer expectation forecast

- Most favorable reviewer profile: theoretical/computational vision science and mechanistic myopia modeling.
- Predictable positive reaction: clarity, falsifiability, and disciplined separation between structure and inference.
- Predictable objection: requests for clinical or external validation if the paper is misread as a method/tool manuscript.
- Mitigation: keep theory/computation/specification language stronger than method/tool/deployment language in title, abstract, cover letter, and introduction.

### Submission-risk traps

- `Validation creep`: language that makes the paper sound like a prospective or externally validated clinical model paper.
- `Clinical implication inflation`: phrases that imply decision support, deployment readiness, or treatment-efficacy conclusions.
- `Causal misread`: writing counterfactuals as if they were treatment-effect estimates.

## Backup target: BMC Ophthalmology

### Fit summary

- Viable backup if Paper 1 is packaged as a computational method/specification manuscript with strong clarity on non-clinical intended use.
- Backup risk is higher because the ophthalmology readership may default to clinical expectations more quickly than Vision Research.

### Journal constraints to carry into backup submission

- Article type: `Research article`
- Abstract format: `Structured; <=350 words; Background / Methods / Results / Conclusions (+ Trial registration if applicable)`
- Word limit: `not clearly specified`
- Figure/table limits: `not clearly specified`
- Supplementary policy: additional files supported; general guidance states `20 MB` max per additional file
- Open-access note: open access
- Data/code policy: explicit `Availability of data and materials` declaration; repository deposition may be expected depending on norms
- AI disclosure note: LLMs are not authors; use should be documented in Methods or suitable alternative

### Backup adaptation deltas

- Recast the abstract into the required structured form without turning Paper 1 into a validation study.
- In `Methods`, describe the model specification and boundary architecture, not empirical validation performance.
- In `Results`, if the journal structure forces a results-like heading, keep it limited to what the manuscript establishes at the specification level, not to unperformed validation claims.
- Keep limitations and intended non-use unusually explicit to counter clinically oriented reviewer expectations.

### Backup reviewer expectation forecast

- Likely focus on endpoint definitions, measurement context, and what is evidence versus hypothesis.
- Likely pressure point: requests for datasets, outcomes, or validation framing if the manuscript title or abstract sounds clinically forward.
- Recommended posture: if those expectations become dominant at submission stage, treat fit as weaker rather than stretching the paper beyond scope.

### Backup submission-risk traps

- Paper 1 read as a prediction-model paper or clinical tool claim.
- Data availability statement too thin relative to BMC transparency expectations.

## Hard no-go phrasings

Avoid wording that implies:

- `clinically validated`
- `prospectively validated`
- `externally validated performance`
- `ready for clinical use`
- `decision support`
- `treatment effect`
- `causal effect`
- `therapeutic superiority`
- `proves efficacy`
- `clinical norm`
- `normative population reference`

## Boundary reminders

- Paper 1 remains a foundational / theoretical / scientific specification paper.
- Do not force it into prediction-model, validation-study, or therapeutic-ranking framing.
- Keep counterfactuals explicitly `model-conditioned`.
- Keep `AL` primary and `SE` secondary.
- Keep the population layer as a frozen operating point, not a clinical norm.
- Align any submission-ready AI wording with [AI_USE_DISCLOSURE.md](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/papers/common/AI_USE_DISCLOSURE.md).
- Align tone and citation posture with [REFERENCE_POLICY.md](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/papers/common/REFERENCE_POLICY.md).
