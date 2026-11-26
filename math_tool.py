"""Simple math utility functions for CI/CD demonstration."""


def add_numbers(a, b):
    """Return the sum of two numbers."""
    return a + b


def subtract_numbers(a, b):
    """Return the difference of two numbers."""
    return a - b


def multiply_numbers(a, b):
    """Return the product of two numbers."""
    return a * b


def divide_numbers(a, b):
    """Return the quotient of two numbers."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


if __name__ == "__main__":
    print("2 + 3 =", add_numbers(2, 3))
    print("5 - 3 =", subtract_numbers(5, 3))
    print("4 * 3 =", multiply_numbers(4, 3))
    print("10 / 2 =", divide_numbers(10, 2))
