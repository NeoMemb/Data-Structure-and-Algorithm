"""Basic algorithms - the foundation for everything that follows.

These functions demonstrate core algorithmic thinking: iteration, recursion,
and mathematical reasoning. Each includes complexity analysis.
"""

from typing import List


def factorial(n: int) -> int:
    """Compute n! iteratively.

    The factorial of n (written n!) is the product of all positive integers
    less than or equal to n.

        0! = 1          (by definition)
        1! = 1
        5! = 5 * 4 * 3 * 2 * 1 = 120

    Args:
        n: A non-negative integer.

    Returns:
        The factorial of n.

    Raises:
        ValueError: If n is negative.

    Complexity:
        Time:  O(n)
        Space: O(1)
    """
    if n < 0:
        raise ValueError("factorial is not defined for negative numbers")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def factorial_recursive(n: int) -> int:
    """Compute n! recursively.

    Uses the mathematical definition: n! = n * (n-1)!

    Args:
        n: A non-negative integer.

    Returns:
        The factorial of n.

    Raises:
        ValueError: If n is negative.

    Complexity:
        Time:  O(n)
        Space: O(n) due to call stack
    """
    if n < 0:
        raise ValueError("factorial is not defined for negative numbers")
    if n <= 1:
        return 1
    return n * factorial_recursive(n - 1)


def fibonacci(n: int) -> List[int]:
    """Return the first n Fibonacci numbers.

    The Fibonacci sequence starts with 0, 1, and each subsequent number is
    the sum of the two preceding ones:

        0, 1, 1, 2, 3, 5, 8, 13, 21, ...

    Args:
        n: How many numbers to generate (must be >= 0).

    Returns:
        A list of the first n Fibonacci numbers.

    Complexity:
        Time:  O(n)
        Space: O(n) for the output list
    """
    if n <= 0:
        return []
    if n == 1:
        return [0]
    fibs = [0, 1]
    for _ in range(2, n):
        fibs.append(fibs[-1] + fibs[-2])
    return fibs


def is_prime(n: int) -> bool:
    """Check whether n is a prime number.

    A prime number is a natural number greater than 1 that has no positive
    divisors other than 1 and itself.

    We only need to check divisors up to sqrt(n) because if n = a * b, then
    at least one of a or b must be <= sqrt(n).

    Args:
        n: The number to test.

    Returns:
        True if n is prime, False otherwise.

    Complexity:
        Time:  O(sqrt(n))
        Space: O(1)
    """
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True


def is_power_of_two(n: int) -> bool:
    """Check whether n is a power of two.

    Uses the bit trick: a power of two in binary has exactly one 1 bit.
    Subtracting 1 flips all bits up to and including that 1 bit, so
    n & (n - 1) == 0 for powers of two.

        8 = 1000, 7 = 0111 -> 8 & 7 = 0000  (power of two)
        6 = 0110, 5 = 0101 -> 6 & 5 = 0100  (not a power of two)

    Args:
        n: The number to test.

    Returns:
        True if n is a power of two.

    Complexity:
        Time:  O(1)
        Space: O(1)
    """
    return n > 0 and (n & (n - 1)) == 0


def linear_search(arr: List, target) -> int:
    """Find the index of target in arr by checking each element.

    The simplest search: walk through the list one element at a time.

    Args:
        arr: The list to search.
        target: The value to find.

    Returns:
        The index of target, or -1 if not found.

    Complexity:
        Time:  O(n)
        Space: O(1)
    """
    for i, item in enumerate(arr):
        if item == target:
            return i
    return -1


def binary_search(arr: List, target) -> int:
    """Find the index of target in a *sorted* arr.

    Binary search repeatedly divides the search interval in half:
    if the target is less than the middle element, search the left half;
    otherwise search the right half.

    Args:
        arr: A sorted list to search.
        target: The value to find.

    Returns:
        The index of target, or -1 if not found.

    Complexity:
        Time:  O(log n)
        Space: O(1)
    """
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1
