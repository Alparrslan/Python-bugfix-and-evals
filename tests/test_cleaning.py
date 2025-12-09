import pytest

from bugfix_evals.data.cleaning import coerce_float_list, drop_nulls
from bugfix_evals.core.errors import ValidationError


def test_coerce_float_list_basic():
    assert coerce_float_list([1, "2.5", 3.0]) == [1.0, 2.5, 3.0]


def test_coerce_float_list_none_disallowed():
    with pytest.raises(ValidationError):
        coerce_float_list([1, None])


def test_coerce_float_list_none_allowed():
    assert coerce_float_list([1, None, "2"], allow_none=True) == [1.0, None, 2.0]


def test_drop_nulls():
    assert drop_nulls([1.0, None, 2.0]) == [1.0, 2.0]
