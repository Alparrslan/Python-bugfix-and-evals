import pytest

from bugfix_evals.core.types import WindowSpec
from bugfix_evals.core.errors import ValidationError
from bugfix_evals.finance.event_windows import build_event_windows


def test_build_event_windows_basic():
    res = build_event_windows(10, [5], WindowSpec(pre=2, post=1))
    assert res[0].window_indices == [3, 4, 5, 6]


def test_build_event_windows_drop_oob():
    res = build_event_windows(5, [0], WindowSpec(pre=2, post=2))
    assert res[0].window_indices == [0, 1, 2]


def test_build_event_windows_strict_oob_raises():
    with pytest.raises(ValidationError):
        build_event_windows(5, [0], WindowSpec(pre=2, post=2), drop_out_of_bounds=False)


def test_build_event_windows_requires_sorted_unique():
    with pytest.raises(ValidationError):
        build_event_windows(10, [5, 2], WindowSpec(pre=1, post=1))
