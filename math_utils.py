"""
Advanced mathematical utility functions.
"""
import math
from typing import List


def factorial(n: int) -> int:
    """Calculate the factorial of a number."""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if n == 0 or n == 1:
        return 1
    return math.factorial(n)


def fibonacci(n: int) -> List[int]:
    """Generate Fibonacci sequence up to n terms."""
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    
    fib = [0, 1]
    for i in range(2, n):
        fib.append(fib[i-1] + fib[i-2])
    return fib


def is_prime(n: int) -> bool:
    """Check if a number is prime."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True


def greatest_common_divisor(a: int, b: int) -> int:
    """Find the greatest common divisor of two numbers."""
    return math.gcd(a, b)


def least_common_multiple(a: int, b: int) -> int:
    """Find the least common multiple of two numbers."""
    return abs(a * b) // math.gcd(a, b)

