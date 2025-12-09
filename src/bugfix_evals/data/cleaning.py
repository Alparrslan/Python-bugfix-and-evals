from __future__ import annotations

from typing import Iterable, Sequence

from ..core.errors import ValidationError


def coerce_float_list(values: Iterable[object], *, allow_none: bool = False) -> list[float | None]:
    """Coerce iterable values into a list of floats.

    Args:
        values: iterable of values
        allow_none: if True, None values are preserved.

    Raises:
        ValidationError: if conversion fails.
    """
    out: list[float | None] = []
    for v in values:
        if v is None:
            if allow_none:
                out.append(None)
                continue
            raise ValidationError("None value encountered while allow_none=False.")
        try:
            out.append(float(v))
        except (TypeError, ValueError) as e:
            raise ValidationError(f"Failed to coerce value to float: {v!r}") from e
    return out


def drop_nulls(values: Sequence[float | None]) -> list[float]:
    """Drop None values while preserving order."""
    return [v for v in values if v is not None]
