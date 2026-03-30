from __future__ import annotations

from typing import Iterable, List

from myopia_twin._legacy import warn_direct_legacy_import
from myopia_twin.model.dynamics import step
from myopia_twin.model.state import EyeState, ModelParams
from myopia_twin.treatment.ontology import ControlInput

warn_direct_legacy_import(
    direct_path="myopia_twin.simulation.simulate",
    compat_path="myopia_twin.compat.legacy.simulation",
    v1_path="myopia_twin.synthetic",
)



def simulate_path(
    initial_state: EyeState,
    controls: Iterable[ControlInput],
    params: ModelParams | None = None,
    parental_myopia_count: int = 0,
    dt_months: float = 1.0,
) -> List[EyeState]:
    """Propagate the digital twin forward under a sequence of controls."""

    params = params or ModelParams()
    path = [initial_state]
    state = initial_state
    for control in controls:
        state = step(
            state=state,
            control=control,
            params=params,
            parental_myopia_count=parental_myopia_count,
            dt_months=dt_months,
        )
        path.append(state)
    return path
