from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence

from ..core.errors import ValidationError
from ..core.types import WindowSpec
from ..core.validators import require_sorted_unique_ints


@dataclass(frozen=True)
class EventWindowResult:
    event_index: int
    window_indices: list[int]


def build_event_windows(
    series_length: int,
    event_indices: Sequence[int],
    spec: WindowSpec,
    *,
    drop_out_of_bounds: bool = True,
) -> list[EventWindowResult]:
    """Build index windows around events.

    This is a small but high-signal example of:
    - validation
    - explicit behavior switches
    - edge-case handling

    Args:
        series_length: length of the underlying time series (>0)
        event_indices: sorted unique non-negative indices
        spec: window specification
        drop_out_of_bounds: if True, clip out-of-bounds indices.
                            if False, raise for any out-of-bounds window.

    Returns:
        A list of EventWindowResult.
    """
    if series_length <= 0:
        raise ValidationError("series_length must be positive.")

    require_sorted_unique_ints(list(event_indices), "event_indices")

    results: list[EventWindowResult] = []

    for idx in event_indices:
        start = idx - spec.pre
        end = idx + spec.post
        window = list(range(start, end + 1))

        if drop_out_of_bounds:
            window = [i for i in window if 0 <= i < series_length]
            if len(window) == 0:
                continue
        else:
            if start < 0 or end >= series_length:
                raise ValidationError("Event window out of bounds.")

        results.append(EventWindowResult(event_index=idx, window_indices=window))

    return results
