import pytest

from bugfix_evals.algorithms.rolling import rolling_mean
from bugfix_evals.core.errors import ValidationError


def test_rolling_mean_padding():
    assert rolling_mean([1.0, 2.0, 3.0], 2) == [None, 1.5, 2.5]


def test_rolling_mean_window_one():
    assert rolling_mean([1.0, 2.0, 3.0], 1) == [1.0, 2.0, 3.0]


def test_rolling_mean_empty():
    assert rolling_mean([], 3) == []


def test_rolling_mean_invalid_window():
    with pytest.raises(ValidationError):
        rolling_mean([1.0], 0)
