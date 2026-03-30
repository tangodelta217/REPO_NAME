# Inicio rápido para Codex CLI

## 1. Abrir el repo
```bash
cd myopia-digital-twin-v0
```

## 2. Instalar dependencias del repo
```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
pip install pytest
```

## 3. Verificar el estado base
```bash
pytest
```

## 4. Entrar a Codex CLI
```bash
codex
```

## 5. Ejecutar prompts en este orden
1. `prompts/codex_cli/01_gap_audit_prompt.txt`
2. `prompts/codex_cli/02_paper2_simulations_prompt.txt`
3. `prompts/codex_cli/03_constrained_fit_prompt.txt`

## 6. Revisión desde ChatGPT Project
Usar `prompts/chatgpt_project/REVIEWER_PROMPT.txt` para revisar diffs o commits de Codex.
