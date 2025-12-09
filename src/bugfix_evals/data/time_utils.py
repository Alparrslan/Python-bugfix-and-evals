from __future__ import annotations

from datetime import date, datetime

from ..core.errors import ValidationError


def parse_iso_date(s: str) -> date:
    """Parse an ISO date string (YYYY-MM-DD) into a date."""
    try:
        return datetime.strptime(s, "%Y-%m-%d").date()
    except ValueError as e:
        raise ValidationError(f"Invalid ISO date: {s!r}") from e
