# P1 Response To Reviewers Seed

## Usage

- Seed only.
- Use for expected objections in a foundational manuscript.
- Do not answer with unsupported data, new numerics, or new validation claims.

## Response header

- Manuscript title: `A Deterministic State-Space Digital Twin for Pediatric Axial Myopia Progression and Model-Conditioned Counterfactuals`
- Journal: `TBD`
- Revision round: `TBD`

## Standard response framing

- Thank the reviewers briefly and directly.
- Distinguish clarification, editorial revision, and out-of-scope request.
- Anchor responses in the canon, the Paper 1 closeout bundle, and the manuscript claim boundary.

## Expected objections and conservative response seeds

### 1. "This should be a validation paper."

- Response seed: `We agree that empirical validation is important. However, the present manuscript is intentionally framed as a foundational and scientific specification paper. We have revised the text to make explicit that clinical validation, external performance, and readiness claims are outside the scope of Paper 1.`

### 2. "The model appears to imply causal treatment effects."

- Response seed: `We do not interpret the model outputs as causal treatment effects. We have kept counterfactual language explicitly model-conditioned and have clarified that the manuscript does not claim causal inference.`

### 3. "Why is axial length prioritized over spherical equivalent?"

- Response seed: `We have clarified that axial length is treated as the primary structural endpoint, while spherical equivalent remains a required secondary clinical output. This distinction is central to the model because refractive and structural signals are not interchangeable in all contexts, particularly in the presence of orthokeratology-related optical effects.`

### 4. "Why use a deterministic model?"

- Response seed: `The deterministic core is a design choice made to preserve interpretability, auditability, and tractability under sparse longitudinal data. We do not present determinism as a universal physiological truth, but as the explicit scientific object of this foundational manuscript.`

### 5. "Why is the canonical state limited to three variables?"

- Response seed: `The three-state formulation is the closed canonical model for scientific claims in v1. We have clarified that this is a design decision intended to preserve a low-dimensional and auditable framework under sparse follow-up, and that legacy higher-dimensional bootstrap paths are outside the canonical claim surface.`

### 6. "The population layer looks normative."

- Response seed: `We have revised the text to state more explicitly that the population layer is a frozen operating point for reproducible simulation and constrained inference, not an external clinical norm or percentile reference.`

### 7. "beta_C reads like absolute efficacy."

- Response seed: `We have clarified that beta_C is a relative and adimensional structural signature rather than an absolute efficacy quantity. The magnitude of structural treatment response remains at the child level through xi.`

### 8. "beta_N is unclear."

- Response seed: `We have clarified that beta_N is reserved for the direct optical/corneal pathway and is not a structural efficacy term. In v1, this distinction is particularly important for orthokeratology.`

### 9. "The inferential regimes read like a validation hierarchy."

- Response seed: `The A/B/C/D regime policy is intended as an inference boundary, not as a validation hierarchy. Its role is to limit interpretation according to observational support and to reduce overclaim under sparse data.`

### 10. "The manuscript should include more empirical evidence."

- Response seed: `We agree that empirical evidence will be necessary for later stages of the program. In the present manuscript, however, our aim is to define the scientific object, the claim boundary, and the interpretive limitations that later empirical work must respect.`

## Reusable short blocks

### Scope boundary

- Template: `This manuscript is intended as a foundational/theoretical specification paper rather than a clinical validation study. We have clarified this boundary in the revised text.`

### Causality boundary

- Template: `We do not interpret the model outputs as causal treatment effects. We have revised the text to keep counterfactual language explicitly model-conditioned.`

### Operating point boundary

- Template: `The population layer in v1 is presented as a frozen operating point for reproducible research use, not as a normative external clinical reference.`

### beta_C / beta_N semantics

- Template: `We have clarified that beta_C is a relative structural signature and not an absolute efficacy quantity, and that beta_N marks the direct optical/corneal channel rather than structural slowing.`

### Out-of-scope validation request

- Template: `We agree that empirical validation is important, but that analysis lies outside the scope of the present foundational manuscript and is not claimed here.`

## Reviewer comment log

| reviewer | comment id | comment summary | response owner | response status | manuscript action |
|---|---|---|---|---|---|
| `TBD` | `TBD` | `TBD` | `TBD` | `TBD` | `TBD` |
