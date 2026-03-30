from __future__ import annotations

from pathlib import Path

import pytest

LEGACY_TEST_BASENAMES = {
    "test_legacy_compat_imports.py",
    "test_observation.py",
    "test_simulation.py",
}


def pytest_ignore_collect(collection_path: Path, config: pytest.Config) -> bool:
    markexpr = (config.option.markexpr or "").strip()
    return markexpr == "v1" and collection_path.name in LEGACY_TEST_BASENAMES


def pytest_collection_modifyitems(config: pytest.Config, items: list[pytest.Item]) -> None:
    del config
    for item in items:
        basename = Path(str(item.fspath)).name
        if basename in LEGACY_TEST_BASENAMES:
            item.add_marker(pytest.mark.legacy)
        else:
            item.add_marker(pytest.mark.v1)
