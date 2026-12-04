import pytest
from calculator import add, divide, is_even


def test_add():
    assert add(2, 3) == 5


def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(1, 0)


@pytest.mark.parametrize("n, expected", [
    (2, True),
    (3, False),
    (0, True),
    (-4, True),
])
def test_is_even(n, expected):
    assert is_even(n) == expected
