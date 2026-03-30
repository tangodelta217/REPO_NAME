# P1 Figure Inventory

## Usage

- Working inventory for the current manuscript package.
- Main-text figures only unless a supplement is later required.

| fig_id | status | section anchor | figure purpose | main message | data/source basis | manuscript risk note | owner |
|---|---|---|---|---|---|---|---|
| Fig 1 | `planned` | `Clinical problem and intended use` | define the clinical task and manuscript scope | sparse longitudinal pediatric myopia requires a structural and longitudinal framing, not isolated refractive reading | `P1_MASTER.md`; `docs/research/PAPER_1_THEORY.md` | avoid implying clinical deployment | `TBD` |
| Fig 2 | `planned` | `Canonical state-space specification` | show the canonical three-state backbone | the scientific core is `x_t = [L_t, C_t, N_t]^T` with `mu_t` as slow parametric drive | `spec/MATH_MODEL_v1.md`; `docs/adr/ADR-0004-minimal-publicable-dynamics.md` | avoid adding extra states or noncanonical pathways | `TBD` |
| Fig 3 | `planned` | `Observation and control semantics` | show observation/control flow and ortho-k separation | AL and SE do not carry identical structural information, and ortho-k preserves a direct optical/corneal path | `spec/MATH_MODEL_v1.md`; `spec/POPULATION_LAYER_v1.md` | avoid equating refractive shift with structural slowing | `TBD` |
| Fig 4 | `planned` | `Inference boundary by regimes A/B/C/D` | summarize inferential boundary and counterfactual boundary | regime policy limits interpretation; counterfactuals remain model-conditioned | `spec/INFERENCE_SPEC_v1.md`; `docs/research/PAPER_1_THEORY.md` | avoid implying validation or causal inference | `TBD` |

## Notes

- This inventory is consistent with the minimum figure inventory already stated in `docs/research/PAPER_1_THEORY.md`.
- Mark any figure as `blocked` if later wording drifts into validation, causal language, or therapeutic ranking.
