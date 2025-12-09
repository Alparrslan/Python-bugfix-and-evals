from __future__ import annotations

from dataclasses import dataclass

Number = int | float


@dataclass(frozen=True)
class WindowSpec:
    """Event window specification.

    pre:  number of observations before the event index (>=0)
    post: number of observations after the event index (>=0)
    """

    pre: int
    post: int

    def __post_init__(self) -> None:
        if self.pre < 0 or self.post < 0:
            raise ValueError("WindowSpec pre/post must be non-negative.")
