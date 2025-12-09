from __future__ import annotations

from typing import Sequence

from ..core.errors import ValidationError


def simple_returns(prices: Sequence[float]) -> list[float]:
    """Compute simple returns from a price series.

    Returns:
        r_t = (p_t / p_{t-1}) - 1

    Args:
        prices: positive price series.

    Raises:
        ValidationError: if any price <= 0
    """
    if len(prices) < 2:
        return []
    if any(p <= 0 for p in prices):
        raise ValidationError("prices must be positive.")

    out: list[float] = []
    for p0, p1 in zip(prices, prices[1:]):
        out.append((p1 / p0) - 1.0)
    return out


def log_returns(prices: Sequence[float]) -> list[float]:
    """Compute log returns from a price series."""
    import math

    if len(prices) < 2:
        return []
    if any(p <= 0 for p in prices):
        raise ValidationError("prices must be positive.")

    return [math.log(p1 / p0) for p0, p1 in zip(prices, prices[1:])]
