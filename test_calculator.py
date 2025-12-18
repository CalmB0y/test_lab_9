import pytest
from calculator import Calculator


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (1, 2, 3),
        (0, 0, 0),
        (-1, 5, 4),
        (2.5, 2.5, 5.0)
    ]
)
def test_add(a, b, expected):
    calc = Calculator()
    assert calc.add(a, b) == expected


def test_divide():
    calc = Calculator()
    assert calc.divide(10, 2) == 5


def test_divide_by_zero():
    calc = Calculator()
    with pytest.raises(ZeroDivisionError):
        calc.divide(10, 0)


@pytest.mark.parametrize(
    "number, expected",
    [
        (2, True),
        (3, True),
        (4, False),
        (1, False),
        (0, False),
        (-5, False),
        (17, True)
    ]
)
def test_is_prime_number(number, expected):
    calc = Calculator()
    assert calc.is_prime_number(number) == expected
