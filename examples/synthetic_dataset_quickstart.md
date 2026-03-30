# Synthetic Dataset Quickstart

## Goal

Construir una cohorte sintética reproducible y exportarla para QA, demos y benchmarking interno.

## Minimal Example

```python
from myopia_twin.synthetic import build_demo_synthetic_dataset, export_synthetic_dataset

dataset = build_demo_synthetic_dataset(seed=101)
print(dataset.summary())

manifest = export_synthetic_dataset(dataset, "artifacts/synthetic_demo")
print(manifest)
```

## Benchmark Example

```python
from myopia_twin.synthetic import build_benchmark_synthetic_dataset

dataset = build_benchmark_synthetic_dataset(seed=202)
print(dataset.summary()["regime_counts"])
```

## What You Get

- cohortas `demo` y `benchmark`
- trayectorias latentes mensuales completas
- visitas sparse con provenance-aware observation operator
- casos `same_device` y `mixed_device`
- escenarios ortho-k con contaminación y washout
- export bundle con `parquet`, `csv`, `jsonl`, `schema` y `DATA_CARD.md`

## Important Boundary

- El dataset es sintético y auditado, no evidencia real.
- No usarlo para claims clínicos.
- Los casos `blocked` y `low_confidence` son intencionales para ejercitar abstención y QA del runtime.
