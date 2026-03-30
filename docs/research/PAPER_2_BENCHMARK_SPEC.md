# Paper 2 Benchmark And Synthetic Falsification Spec

## Status

Accepted for repository-level Paper 2 stress testing.

## Purpose

This benchmark package exists to stress the deterministic v1 runtime under synthetic but provenance-aware edge cases.
It is not a clinical validation package, not a transportability claim, and not a threshold-approval harness.

## Truth Hierarchy

### Evidence Established

- AL is the primary structural endpoint.
- The canonical latent state remains `[L_t, C_t, N_t]^T` with monthly time step.
- The base dynamics remain deterministic and do not include free process noise.
- Ortho-k requires optical/corneal separation and cannot be read as automatic structural slowing.
- Provenance can block or downgrade structural interpretation.

### Working Hypothesis

- Synthetic recovery, visit ablation, provenance degradation and metadata misspecification can expose identifiability limits and overclaim risks before real external validation.
- Abstention-aware evaluation is a positive benchmark outcome when provenance or support are insufficient.

### Design Decisions

- The benchmark reuses the same runtime semantics for synthetic generation, observation materialization, constrained fitting, set-valued inference and robust counterfactual ranking.
- The benchmark cohort is a deterministic synthetic suite with forced regime/scenario coverage.
- Case materialization produces `patient_longitudinal` payloads and then runs the normal loader/classifier/fitter stack.
- Provenance degradation and misspecification are versioned repo policies, not universal clinical truths.

### Speculation

- Any failure pattern seen here may motivate future study, but it is not evidence about external clinical cohorts by itself.

## Experimental Slices

### Recovery

- One canonical case per synthetic patient/eye.
- Reports support-aware parameter recovery error plus AL/SE forecast MAE.

### Visit Ablation

- Replays the same truth case with `1/2/3/4` retained visits.
- Tracks abstention and feasible-set contraction against the one-visit reference.

### Provenance Degradation

- Stresses same-device, mixed-harmonized and mixed-unharmonized acquisition.
- Stresses cycloplegic vs non-cycloplegic SER semantics.
- Stresses clean vs ortho-k contaminated observation semantics.
- Stresses adherence metadata as `known / noisy / unknown`.

### Misspecification

- Includes hidden ortho-k contamination presented as native.
- Includes stabilized post-washout cases overblocked as unresolved.
- Includes cessation/rebound-like cases misreported as stable therapy.

### Ranking Stability

- Runs abstention-aware counterfactual evaluation on C/D cases.
- Separates descriptive point ranking stability from robust interpretability.

## Required Matrix Coverage

The union of benchmark slices must cover:

- regimes `A/B/C/D`
- `1/2/3/4` visits
- same-device vs mixed-device
- cycloplegic vs non-cycloplegic
- ortho-k clean vs contaminated
- treatment stable vs switch
- adherence known vs noisy vs unknown

Coverage is exported as a machine-readable table and must remain explicit even when some cells abstain.

## Metrics

Minimum exported metrics:

- parameter recovery error
- AL forecast MAE
- SE forecast MAE
- feasible-set contraction
- abstention rate
- false-claim prevention checks
- ranking stability
- ortho-k optical/structural disentanglement checks

Operational notes:

- Parameter recovery is support-aware: it only scores the child-level parameters that the runtime actually supports for that case.
- Feasible-set contraction is reported relative to the one-visit reference case for the same synthetic truth instance.
- Ranking stability remains descriptive unless the robust decision is `evaluable`.

## Outputs

`python -m myopia_twin.cli.run_paper2_benchmark` writes under `results/paper2/benchmark` by default:

- case-level CSVs for each slice
- summary CSVs for each slice
- overall coverage and topline summaries
- reproducible SVG figures
- auto-generated Markdown summary

## Non-Claims

- This package does not validate clinically.
- This package does not approve Paper 2 thresholds.
- This package does not justify causal treatment claims.
- Synthetic success or failure is not a substitute for external validation on real cohorts.
