from __future__ import annotations


def reduced_error_step(
    error_mm: float,
    q_eff_per_month: float,
    net_drive_mm_per_month: float,
    dt_months: float = 1.0,
) -> float:
    """Advance the reduced affine error dynamic.

    e_{t+1} = (1 - dt * q_eff) e_t + dt * net_drive
    """

    if dt_months <= 0.0:
        raise ValueError("dt_months must be positive")
    return (1.0 - dt_months * q_eff_per_month) * error_mm + dt_months * net_drive_mm_per_month


def infer_affine_map_from_three_errors(
    e0: float,
    e1: float,
    e2: float,
    dt_months: float = 1.0,
) -> tuple[float, float]:
    """Infer the affine coefficients a and b from three error states.

    e_{t+1} = a e_t + b
    """

    if dt_months <= 0.0:
        raise ValueError("dt_months must be positive")
    denom = e1 - e0
    if abs(denom) < 1e-12:
        raise ValueError("three visits are not informative when e1 == e0")
    a = (e2 - e1) / denom
    b = e1 - a * e0
    return a, b


def infer_q_eff_from_three_errors(
    e0: float,
    e1: float,
    e2: float,
    dt_months: float = 1.0,
) -> float:
    """Recover q_eff exactly from three informative synthetic visits."""

    a, _ = infer_affine_map_from_three_errors(e0=e0, e1=e1, e2=e2, dt_months=dt_months)
    return (1.0 - a) / dt_months


def infer_net_drive_from_three_errors(
    e0: float,
    e1: float,
    e2: float,
    dt_months: float = 1.0,
) -> float:
    """Recover the net drive term mu - xi * beta_C^T u in a constant-control window."""

    _, b = infer_affine_map_from_three_errors(e0=e0, e1=e1, e2=e2, dt_months=dt_months)
    return b / dt_months


def infer_response_gain_from_two_intercepts(
    b1: float,
    b2: float,
    v1: float,
    v2: float,
    dt_months: float = 1.0,
) -> float:
    """Recover xi from two affine intercepts under distinct treatment exposures.

    Here v_i = beta_C^T u_i and b_i = dt * (mu - xi v_i).
    """

    if dt_months <= 0.0:
        raise ValueError("dt_months must be positive")
    denom = dt_months * (v2 - v1)
    if abs(denom) < 1e-12:
        raise ValueError("treatment exposures must differ to identify response gain")
    return (b1 - b2) / denom
