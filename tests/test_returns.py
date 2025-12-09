import pytest

from bugfix_evals.finance.returns import simple_returns, log_returns
from bugfix_evals.core.errors import ValidationError


def test_simple_returns_basic():
    prices = [100.0, 110.0, 99.0]
    out = simple_returns(prices)
    assert out == [0.1, -0.1]


def test_log_returns_basic():
    prices = [100.0, 110.0]
    out = log_returns(prices)
    assert pytest.approx(out[0], 1e-9) == 0.09531017980432495


def test_returns_short_series():
    assert simple_returns([100.0]) == []
    assert log_returns([100.0]) == []


def test_returns_invalid_prices():
    with pytest.raises(ValidationError):
        simple_returns([100.0, 0.0])
