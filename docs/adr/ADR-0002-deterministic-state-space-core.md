# ADR-0002 — Deterministic state-space core

## Status
Accepted

## Context

The project must start before access to a large real-world dataset and must remain interpretable enough for
scientific publication and clinical review.

## Decision

The core engine will be a **deterministic discrete-time state-space model**.  
Uncertainty will be represented by parameter envelopes / scenario sets, not by stochastic process noise in the base model.

## Consequences

- Forward simulation is reproducible.
- Counterfactual generation is auditable.
- Early identifiability analysis is tractable.
- The model may later be wrapped by Bayesian or ensemble layers without changing the core dynamics.
