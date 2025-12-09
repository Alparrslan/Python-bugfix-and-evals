from __future__ import annotations

from typing import Sequence

from .errors import ValidationError


def require_non_empty(seq: Sequence[object], name: str) -> None:
    if len(seq) == 0:
        raise ValidationError(f"{name} must not be empty.")


def require_sorted_unique_ints(values: Sequence[int], name: str) -> None:
    if any(v < 0 for v in values):
        raise ValidationError(f"{name} must be non-negative integers.")
    if list(values) != sorted(values):
        raise ValidationError(f"{name} must be sorted.")
    if len(set(values)) != len(values):
        raise ValidationError(f"{name} must not contain duplicates.")
