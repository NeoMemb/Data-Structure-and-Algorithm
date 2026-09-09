"""Searching algorithms - techniques for locating elements."""

from typing import List, Optional, TypeVar

T = TypeVar("T")


def linear_search(arr: List[T], target: T) -> int:
    """Linear Search - check every element one by one.

    Works on any list, sorted or not. Returns the first match.

    Args:
        arr: The list to search.
        target: The value to find.

    Returns:
        The index of target, or -1 if not found.

    Complexity:
        Time:  O(n).
        Space: O(1).
    """
    for i, item in enumerate(arr):
        if item == target:
            return i
    return -1


def binary_search(arr: List, target) -> int:
    """Binary Search - repeatedly halve a sorted list.

    Compares the target to the middle element: if equal, return the
    index; if smaller, search the left half; otherwise the right half.

    Args:
        arr: A sorted list.
        target: The value to find.

    Returns:
        The index of target, or -1 if not found.

    Complexity:
        Time:  O(log n).
        Space: O(1).
    """
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        if arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def binary_search_recursive(arr: List, target, low: int = 0, high: int = -1) -> int:
    """Binary Search (recursive variant).

    Same logic as iterative but uses the call stack to track the range.

    Args:
        arr: A sorted list.
        target: The value to find.
        low: The lower bound index.
        high: The upper bound index (-1 means len(arr) - 1).

    Returns:
        The index of target, or -1 if not found.

    Complexity:
        Time:  O(log n).
        Space: O(log n).
    """
    if high == -1:
        high = len(arr) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if arr[mid] == target:
        return mid
    if arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, high)
    return binary_search_recursive(arr, target, low, mid - 1)


def first_occurrence(arr: List, target) -> int:
    """Find the first occurrence of target in a sorted list with duplicates.

    Uses binary search but continues searching left after finding a match.

    Args:
        arr: A sorted list.
        target: The value to find.

    Returns:
        The index of the first occurrence, or -1.

    Complexity:
        Time:  O(log n).
        Space: O(1).
    """
    low, high = 0, len(arr) - 1
    result = -1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            result = mid
            high = mid - 1  # keep searching left
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return result
