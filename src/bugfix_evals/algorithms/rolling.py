from __future__ import annotations

from typing import Sequence

from ..core.errors import ValidationError


def rolling_mean(values: Sequence[float], window: int) -> list[float | None]:
    """Compute rolling mean with None padding until the window is full.

    Design notes:
    - Explicit input contract
    - Stable behavior for empty inputs
    - O(n) with O(1) incremental update

    Args:
        values: sequence of numeric values
        window: positive integer window size

    Returns:
        A list with the same length as `values`.
        The first (window-1) entries are None if len(values) >= window.

    Raises:
        ValidationError: if window <= 0
    """
    if window <= 0:
        raise ValidationError("window must be a positive integer.")
    if len(values) == 0:
        return []

    out: list[float | None] = []
    running = 0.0

    for i, v in enumerate(values):
        running += v
        if i >= window:
            running -= values[i - window]

        if i + 1 < window:
            out.append(None)
        else:
            out.append(running / window)

    return out
