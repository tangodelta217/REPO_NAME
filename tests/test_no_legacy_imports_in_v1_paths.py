from __future__ import annotations

import ast
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FORBIDDEN_MODULE_PREFIXES = (
    "myopia_twin.compat.legacy",
    "myopia_twin.inference.fit_individual",
    "myopia_twin.model.dynamics",
    "myopia_twin.model.observation",
    "myopia_twin.model.state",
    "myopia_twin.simulation.simulate",
)
ALLOWED_IMPORTERS = {
    Path("src/myopia_twin/compat/legacy/inference.py"),
    Path("src/myopia_twin/compat/legacy/model.py"),
    Path("src/myopia_twin/compat/legacy/simulation.py"),
    Path("src/myopia_twin/inference/fit_individual.py"),
    Path("src/myopia_twin/model/dynamics.py"),
    Path("src/myopia_twin/model/observation.py"),
    Path("src/myopia_twin/model/state.py"),
    Path("src/myopia_twin/simulation/simulate.py"),
    Path("tests/test_legacy_compat_imports.py"),
    Path("tests/test_observation.py"),
    Path("tests/test_simulation.py"),
}


def _python_files() -> list[Path]:
    candidates = list((ROOT / "src" / "myopia_twin").rglob("*.py"))
    candidates.extend((ROOT / "tests").rglob("*.py"))
    return sorted(path for path in candidates if "__pycache__" not in path.parts)


def _import_targets(path: Path) -> list[str]:
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    targets: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            targets.extend(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            targets.append(node.module)
            for alias in node.names:
                if alias.name != "*":
                    targets.append(f"{node.module}.{alias.name}")
    return targets


def _is_forbidden(target: str) -> bool:
    return any(
        target == prefix or target.startswith(f"{prefix}.")
        for prefix in FORBIDDEN_MODULE_PREFIXES
    )


def test_v1_paths_do_not_import_legacy_modules() -> None:
    violations: list[str] = []
    for path in _python_files():
        relative_path = path.relative_to(ROOT)
        if relative_path in ALLOWED_IMPORTERS:
            continue
        for target in _import_targets(path):
            if _is_forbidden(target):
                violations.append(f"{relative_path}: {target}")
    assert violations == []
