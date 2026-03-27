import pytest
from calculator import Calculator

@pytest.fixture
def calc():
    return Calculator()

def test_add(calc):
    assert calc.add(2, 3) == 5

@pytest.mark.parametrize("a, b, expected", [
    (2, 3, 5),
    (0, 5, 5),
    (-1, 1, 0),
    (100, 200, 300),
])
def test_add_param(calc, a, b, expected):
    assert calc.add(a, b) == expected

@pytest.mark.parametrize("a, b, expected", [
    (5, 2, 3),
    (10, 5, 5),
    (-1, -1, 0),
])
def test_subtract_param(calc, a, b, expected):
    assert calc.subtract(a, b) == expected

@pytest.mark.parametrize("a, b, expected", [
    (3, 4, 12),
    (0, 10, 0),
    (-2, 3, -6),
])
def test_multiply_param(calc, a, b, expected):
    assert calc.multiply(a, b) == expected

def test_divide_by_zero(calc):
    with pytest.raises(ValueError):
        calc.divide(10, 0)

@pytest.mark.parametrize("a, b, expected", [
    (10, 2, 5),
    (9, 3, 3),
    (5, 2, 2.5),
])
def test_divide_param(calc, a, b, expected):
    assert calc.divide(a, b) == expected