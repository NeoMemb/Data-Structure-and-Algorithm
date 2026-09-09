"""Dynamic Programming - algorithms that solve problems by combining
solutions to overlapping subproblems.

Two key ideas:
1. Overlapping subproblems - the same small problem is solved many times.
2. Optimal substructure - an optimal solution contains optimal solutions
   to its subproblems.

Two implementation styles:
- Top-down (memoization): solve recursively, cache results.
- Bottom-up (tabulation): fill a table from smallest to largest.
"""

from typing import Dict, List, Tuple


def fibonacci(n: int) -> int:
    """Fibonacci - bottom-up (tabulation) approach.

    F(0)=0, F(1)=1, F(n)=F(n-1)+F(n-2).

    Args:
        n: A non-negative integer.

    Returns:
        The n-th Fibonacci number.

    Complexity:
        Time:  O(n)
        Space: O(1)
    """
    if n < 0:
        raise ValueError("n must be non-negative")
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


def fibonacci_memo(n: int, memo: Dict[int, int] = None) -> int:
    """Fibonacci - top-down (memoization) approach.

    Caches results so each subproblem runs only once.

    Args:
        n: A non-negative integer.
        memo: Cache dict (used internally for recursion).

    Complexity:
        Time:  O(n)
        Space: O(n)
    """
    if n < 0:
        raise ValueError("n must be non-negative")
    if n <= 1:
        return n
    if memo is None:
        memo = {}
    if n in memo:
        return memo[n]
    result = fibonacci_memo(n - 1, memo) + fibonacci_memo(n - 2, memo)
    memo[n] = result
    return result


def climb_stairs(n: int) -> int:
    """Climbing Stairs - ways to climb n stairs taking 1 or 2 steps.

    This is Fibonacci in disguise:
    ways(n) = ways(n-1) + ways(n-2), with ways(1)=1, ways(2)=2.

    Args:
        n: Number of stairs (>= 0).

    Returns:
        Number of distinct ways.

    Complexity:
        Time:  O(n)
        Space: O(1)
    """
    if n <= 0:
        return 0
    if n == 1:
        return 1
    if n == 2:
        return 2
    prev, curr = 1, 2
    for _ in range(3, n + 1):
        prev, curr = curr, prev + curr
    return curr


def knapsack(
    capacity: int, weights: List[int], values: List[int]
) -> Tuple[int, List[int]]:
    """Knapsack 0/1 - maximize value given a weight capacity.

    Bottop-up DP. For each item decide: skip it or take it, whichever
    gives more value.

    Args:
        capacity: Maximum total weight.
        weights: Weight of each item.
        values: Value of each item.

    Returns:
        (max_value, indices_of_taken_items).

    Complexity:
        Time:  O(n * capacity)
        Space: O(n * capacity)
    """
    n = len(weights)
    if n == 0 or capacity <= 0:
        return (0, [])

    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(capacity + 1):
            if weights[i - 1] <= w:
                dp[i][w] = max(
                    dp[i - 1][w],
                    values[i - 1] + dp[i - 1][w - weights[i - 1]],
                )
            else:
                dp[i][w] = dp[i - 1][w]

    # Backtrack to find which items were taken
    items: List[int] = []
    w = capacity
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            items.insert(0, i - 1)
            w -= weights[i - 1]

    return (dp[n][capacity], items)


def coin_change(coins: List[int], amount: int) -> int:
    """Coin Change - minimum number of coins to make a given amount.

    dp[a] = minimum coins to make amount a.
    dp[0] = 0, dp[a] = min over coins c <= a of dp[a - c] + 1.

    Args:
        coins: Available coin denominations.
        amount: Target amount (>= 0).

    Returns:
        Minimum number of coins, or -1 if impossible.

    Complexity:
        Time:  O(amount * len(coins))
        Space: O(amount)
    """
    dp = [float("inf")] * (amount + 1)
    dp[0] = 0

    for a in range(1, amount + 1):
        for coin in coins:
            if coin <= a:
                dp[a] = min(dp[a], dp[a - coin] + 1)
    return -1 if dp[amount] == float("inf") else dp[amount]


def longest_common_subsequence(s1: str, s2: str) -> int:
    """Longest Common Subsequence - LCS length of two strings.

    dp[i][j] = LCS length of s1[0..i) and s2[0..j).
    If s1[i-1] == s2[j-1]: dp[i][j] = dp[i-1][j-1] + 1
    Otherwise:            dp[i][j] = max(dp[i-1][j], dp[i][j-1])

    Args:
        s1: First string.
        s2: Second string.

    Returns:
        The length of the LCS.

    Complexity:
        Time:  O(n * m)
        Space: O(min(n, m))
    """
    n, m = len(s1), len(s2)
    if n == 0 or m == 0:
        return 0

    prev = [0] * (m + 1)
    for i in range(1, n + 1):
        curr = [0] * (m + 1)
        for j in range(1, m + 1):
            if s1[i - 1] == s2[j - 1]:
                curr[j] = prev[j - 1] + 1
            else:
                curr[j] = max(prev[j], curr[j - 1])
        prev = curr
    return prev[m]


def longest_increasing_subsequence(arr: List[int]) -> Tuple[int, List[int]]:
    """Longest Increasing Subsequence - length of the LIS.

    Elements need not be contiguous. dp[i] = length of LIS ending at i.

    Args:
        arr: The list to search.

    Returns:
        (length, subsequence).

    Complexity:
        Time:  O(n^2)
        Space: O(n)
    """
    n = len(arr)
    if n == 0:
        return (0, [])

    dp = [1] * n
    prev = [-1] * n

    for i in range(n):
        for j in range(i):
            if arr[j] < arr[i] and dp[j] + 1 > dp[i]:
                dp[i] = dp[j] + 1
                prev[i] = j

    max_index = max(range(n), key=lambda i: dp[i])
    subsequence: List[int] = []
    idx = max_index
    while idx != -1:
        subsequence.insert(0, arr[idx])
        idx = prev[idx]

    return (dp[max_index], subsequence)
