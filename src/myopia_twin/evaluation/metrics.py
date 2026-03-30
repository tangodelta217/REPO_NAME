from __future__ import annotations

from typing import Iterable



def mean_absolute_error(y_true: Iterable[float], y_pred: Iterable[float]) -> float:
    true_list = list(y_true)
    pred_list = list(y_pred)
    if len(true_list) != len(pred_list):
        raise ValueError("y_true and y_pred must have the same length")
    if not true_list:
        raise ValueError("Input sequences cannot be empty")
    return sum(abs(a - b) for a, b in zip(true_list, pred_list)) / len(true_list)
