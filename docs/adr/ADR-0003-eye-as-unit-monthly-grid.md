# ADR-0003 — Eye as unit, child as shared latent source, monthly grid

## Status
Accepted

## Context

A clinically useful engine must support OD/OS asymmetry while preserving common child-level susceptibility and treatment
response.

## Decision

The computational unit is the **eye**.  
Child-level latent parameters are shared across both eyes, while initial states are eye-specific.  
The internal simulation grid is monthly.

## Consequences

- Bilateral fitting becomes possible without requiring identical trajectories.
- External visits can remain irregular and be assimilated onto the monthly grid.
- The project avoids overcommitting to daily dynamics that are not observable in routine practice.
