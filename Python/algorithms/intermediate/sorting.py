"""Sorting algorithms - a collection of classic comparison-based sorts.

Every function takes a list and returns a *new* sorted list, leaving
the original untouched.
"""

from typing import List


def bubble_sort(arr: List) -> List:
    """Bubble Sort - repeatedly swap adjacent elements that are out of order.

    After each pass the largest unsorted element "bubbles up" to its
    final position. The inner loop shrinks because the tail is already
    sorted. An early-exit flag avoids unnecessary passes.

    Args:
        arr: The list to sort.

    Returns:
        A new sorted list.

    Complexity:
        Time:  O(n^2) worst/average, O(n) best (already sorted).
        Space: O(n) for the copy.
    """
    a = list(arr)
    n = len(a)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
        if not swapped:
            break
    return a


def selection_sort(arr: List) -> List:
    """Selection Sort - find the minimum and put it at the front.

    Divides the list into sorted (left) and unsorted (right) regions.
    Each pass scans the unsorted region for the minimum and swaps it
    into the first unsorted position.

    Args:
        arr: The list to sort.

    Returns:
        A new sorted list.

    Complexity:
        Time:  O(n^2) in all cases.
        Space: O(n) for the copy.
    """
    a = list(arr)
    n = len(a)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if a[j] < a[min_idx]:
                min_idx = j
        if min_idx != i:
            a[i], a[min_idx] = a[min_idx], a[i]
    return a


def insertion_sort(arr: List) -> List:
    """Insertion Sort - build the sorted list one element at a time.

    Like sorting a hand of playing cards: pick up the next card and
    slide it into its correct position among the cards already held.

    Args:
        arr: The list to sort.

    Returns:
        A new sorted list.

    Complexity:
        Time:  O(n^2) worst/average, O(n) best.
        Space: O(n) for the copy.
    """
    a = list(arr)
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a


def merge_sort(arr: List) -> List:
    """Merge Sort - divide and conquer.

    Splits the list in half recursively until single elements remain,
    then merges sorted halves back together. The merge step compares
    the front of each half and takes the smaller element.

    Stable: equal elements keep their original relative order.

    Args:
        arr: The list to sort.

    Returns:
        A new sorted list.

    Complexity:
        Time:  O(n log n) in all cases.
        Space: O(n).
    """
    if len(arr) <= 1:
        return list(arr)
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return _merge(left, right)


def _merge(left: List, right: List) -> List:
    """Merge two sorted lists into one sorted list.

    Args:
        left: A sorted list.
        right: A sorted list.

    Returns:
        A new sorted list containing all elements.

    Complexity:
        O(n + m) where n = len(left), m = len(right).
    """
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def quick_sort(arr: List) -> List:
    """Quick Sort - divide and conquer with in-place partitioning.

    Picks a pivot and partitions so that all elements less than the
    pivot come before it and all greater come after. Then recursively
    sorts the two partitions.

    Not stable. Average O(n log n), worst O(n^2) when the pivot is
    always the smallest or largest element.

    Args:
        arr: The list to sort.

    Returns:
        A new sorted list.

    Complexity:
        Time:  O(n log n) average, O(n^2) worst.
        Space: O(n) for the copy, O(log n) stack.
    """
    a = list(arr)
    _quick_sort(a, 0, len(a) - 1)
    return a


def _quick_sort(arr: List, low: int, high: int) -> None:
    if low < high:
        pi = _partition(arr, low, high)
        _quick_sort(arr, low, pi - 1)
        _quick_sort(arr, pi + 1, high)


def _partition(arr: List, low: int, high: int) -> int:
    """Partition using the last element as pivot (Lomuto scheme)."""
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1
