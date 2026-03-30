from __future__ import annotations

from typing import Iterable


Matrix = tuple[tuple[float, ...], ...]
Row = tuple[float, ...]


def linearized_transition_matrix(
    dt_months: float,
    rho_C: float,
    rho_N: float,
    q_eff_per_month: float,
) -> Matrix:
    """Return the 3x3 linearized transition matrix around the emmetropic manifold."""

    return (
        (1.0, -dt_months, 0.0),
        ((1.0 - rho_C) * q_eff_per_month, rho_C, 0.0),
        (0.0, 0.0, rho_N),
    )


def _row_times_matrix(row: Row, matrix: Matrix) -> Row:
    return tuple(sum(row[k] * matrix[k][j] for k in range(len(row))) for j in range(len(matrix[0])))


def _matrix_power(matrix: Matrix, power: int) -> Matrix:
    if power < 0:
        raise ValueError("power must be non-negative")
    size = len(matrix)
    result: list[list[float]] = [[float(i == j) for j in range(size)] for i in range(size)]
    base = [list(r) for r in matrix]
    p = power
    while p > 0:
        if p % 2 == 1:
            result = _matmul(result, base)
        base = _matmul(base, base)
        p //= 2
    return tuple(tuple(x for x in row) for row in result)


def _matmul(a: list[list[float]], b: list[list[float]]) -> list[list[float]]:
    rows, cols, inner = len(a), len(b[0]), len(b)
    out = [[0.0 for _ in range(cols)] for _ in range(rows)]
    for i in range(rows):
        for j in range(cols):
            out[i][j] = sum(a[i][k] * b[k][j] for k in range(inner))
    return out


def determinant_3x3(matrix: Matrix) -> float:
    """Return the determinant of a 3x3 matrix."""

    if len(matrix) != 3 or any(len(row) != 3 for row in matrix):
        raise ValueError("matrix must be 3x3")
    a, b, c = matrix[0]
    d, e, f = matrix[1]
    g, h, i = matrix[2]
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def axial_se_observability_minor(dt_months: float, gamma_L_D_per_mm: float) -> Matrix:
    """Return a non-singular 3x3 minor for the AL+SE observability matrix."""

    return (
        (1.0, 0.0, 0.0),
        (-gamma_L_D_per_mm, 0.0, 1.0),
        (1.0, -dt_months, 0.0),
    )


def axial_se_is_locally_observable(dt_months: float, gamma_L_D_per_mm: float) -> bool:
    """Check local observability under AL + SE using the explicit 3x3 minor."""

    return determinant_3x3(axial_se_observability_minor(dt_months, gamma_L_D_per_mm)) != 0.0


def se_only_observability_matrix(
    dt_months: float,
    rho_C: float,
    rho_N: float,
    q_eff_per_month: float,
    gamma_L_D_per_mm: float,
) -> Matrix:
    """Construct the 3x3 observability matrix under SE-only observation."""

    a = linearized_transition_matrix(dt_months, rho_C, rho_N, q_eff_per_month)
    h0: Row = (-gamma_L_D_per_mm, 0.0, 1.0)
    h1 = _row_times_matrix(h0, a)
    a2 = _matrix_power(a, 2)
    h2 = _row_times_matrix(h0, a2)
    return (h0, h1, h2)


def se_only_observability_determinant(
    dt_months: float,
    rho_C: float,
    rho_N: float,
    q_eff_per_month: float,
    gamma_L_D_per_mm: float,
) -> float:
    """Return the determinant of the SE-only 3x3 observability matrix."""

    return determinant_3x3(
        se_only_observability_matrix(
            dt_months=dt_months,
            rho_C=rho_C,
            rho_N=rho_N,
            q_eff_per_month=q_eff_per_month,
            gamma_L_D_per_mm=gamma_L_D_per_mm,
        )
    )


def discrete_local_stability_sufficient(
    dt_months: float,
    rho_N: float,
    q_eff_per_month: float,
) -> bool:
    """Check the practical sufficient condition used in the mathematical spec."""

    return 0.0 < rho_N < 1.0 and 0.0 < dt_months * q_eff_per_month < 1.0
