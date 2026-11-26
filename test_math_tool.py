"""Unit tests for math_tool.py using pytest."""

import pytest
from math_tool import (
    add_numbers,
    subtract_numbers,
    multiply_numbers,
    divide_numbers,
)


def test_add_numbers():
    assert add_numbers(2, 3) == 5
    assert add_numbers(-1, 1) == 0
    assert add_numbers(0, 0) == 0


def test_subtract_numbers():
    assert subtract_numbers(5, 3) == 2
    assert subtract_numbers(3, 5) == -2


def test_multiply_numbers():
    assert multiply_numbers(4, 3) == 12
    assert multiply_numbers(-2, 3) == -6


def test_divide_numbers():
    assert divide_numbers(10, 2) == 5
    assert divide_numbers(7, 2) == 3.5
    with pytest.raises(ValueError):
        divide_numbers(10, 0)
