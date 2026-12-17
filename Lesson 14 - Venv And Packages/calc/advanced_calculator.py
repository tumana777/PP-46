from .simple_calculator import add, subtract

def power(base, exponent):
    """Returns the result of raising base to the power of exponent."""
    return base ** exponent

def factorial(n):
    """Returns the factorial of n."""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    elif n == 0 or n == 1:
        return 1
    else:
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result