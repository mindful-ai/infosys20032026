# Pytest Workshop Handout

## Introduction

This handout introduces pytest with examples using a Calculator class,
including fixtures and parameterized tests.

------------------------------------------------------------------------

## What is Pytest?

Pytest is a Python testing framework that allows simple and scalable
testing using plain assert statements.

------------------------------------------------------------------------

## What is a Fixture?

A fixture in pytest is a reusable setup component that: - Creates test
data or objects - Prepares environment before tests run - Optionally
cleans up afterward

Think: common setup logic shared across tests.

------------------------------------------------------------------------

## What are Parameterized Tests?

Parameterized tests allow: - Running the same test with multiple
inputs - Avoiding repetitive test functions - Improving test coverage

Think: same test, many data cases.

------------------------------------------------------------------------

## Calculator Example

### calculator.py

``` python
class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b
```

------------------------------------------------------------------------

## Tests with Fixtures and Parameterization

### test_calculator.py

``` python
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
```

------------------------------------------------------------------------

## Running Tests

``` bash
pytest -v
```

------------------------------------------------------------------------

## Key Takeaways

-   Fixtures provide reusable setup
-   Parameterized tests improve coverage
-   Pytest uses simple assert statements
-   Clean and scalable testing approach
