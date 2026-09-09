/**
 * Dynamic Programming - algorithms that solve problems by combining
 * solutions to overlapping subproblems.
 *
 * Two key ideas:
 * 1. Overlapping subproblems - the same small problem is solved many times.
 * 2. Optimal substructure - an optimal solution contains optimal solutions
 *    to its subproblems.
 *
 * Two implementation styles:
 * - Top-down (memoization): solve recursively, cache results.
 * - Bottom-up (tabulation): fill a table from smallest to largest.
 *
 * @module dynamicProgramming
 * @author Ariori Abdulrafiu
 * @version 1.0
 * @since 3.0.0
 */

/**
 * Fibonacci - bottom-up (tabulation) approach.
 *
 * F(0)=0, F(1)=1, F(n)=F(n-1)+F(n-2).
 *
 * @param {number} n
 * @returns {number} The n-th Fibonacci number.
 * @complexity Time O(n), Space O(1)
 */
function fibonacci(n) {
    if (n < 0) throw new Error("n must be non-negative");
    if (n <= 1) return n;

    let a = 0;
    let b = 1;
    for (let i = 2; i <= n; i++) {
        [a, b] = [b, a + b];
    }
    return b;
}

/**
 * Fibonacci - top-down (memoization) approach.
 *
 * Demonstrates the caching pattern. A Map stores already-computed
 * results so each subproblem runs only once.
 *
 * @param {number} n
 * @param {Map<number, number>} memo
 * @returns {number}
 * @complexity Time O(n), Space O(n)
 */
function fibonacciMemo(n, memo = new Map()) {
    if (n < 0) throw new Error("n must be non-negative");
    if (n <= 1) return n;
    if (memo.has(n)) return memo.get(n);
    const result = fibonacciMemo(n - 1, memo) + fibonacciMemo(n - 2, memo);
    memo.set(n, result);
    return result;
}

/**
 * Climbing Stairs - number of ways to climb n stairs taking 1 or 2 steps.
 *
 * This is Fibonacci in disguise:
 * ways(n) = ways(n-1) + ways(n-2), with ways(1)=1, ways(2)=2.
 *
 * @param {number} n
 * @returns {number} Number of distinct ways.
 * @complexity Time O(n), Space O(1)
 */
function climbStairs(n) {
    if (n <= 0) return 0;
    if (n === 1) return 1;
    if (n === 2) return 2;

    let prev = 1;
    let curr = 2;
    for (let i = 3; i <= n; i++) {
        [prev, curr] = [curr, prev + curr];
    }
    return curr;
}

/**
 * Knapsack 0/1 - maximize value given a weight capacity.
 *
 * Bottom-up DP. dp[i][w] = max value using the first i items with
 * capacity w.
 *
 * For each item decide: skip it (dp[i-1][w]) or take it (value +
 * dp[i-1][w-weight]), whichever gives more value.
 *
 * @param {number} capacity
 * @param {Array<number>} weights
 * @param {Array<number>} values
 * @returns {{maxValue: number, items: Array<number>}}
 * @complexity Time O(n * capacity), Space O(n * capacity)
 */
function knapsack(capacity, weights, values) {
    const n = weights.length;
    if (n === 0) return { maxValue: 0, items: [] };

    // dp[i][w] = max value using first i items with capacity w
    const dp = Array.from({ length: n + 1 }, () =>
        new Array(capacity + 1).fill(0)
    );

    for (let i = 1; i <= n; i++) {
        for (let w = 0; w <= capacity; w++) {
            if (weights[i - 1] <= w) {
                dp[i][w] = Math.max(
                    dp[i - 1][w], // skip item i
                    values[i - 1] + dp[i - 1][w - weights[i - 1]] // take it
                );
            } else {
                dp[i][w] = dp[i - 1][w];
            }
        }
    }

    // Backtrack to find which items were taken
    const items = [];
    let w = capacity;
    for (let i = n; i > 0; i--) {
        if (dp[i][w] !== dp[i - 1][w]) {
            items.unshift(i - 1); // item i-1 was taken
            w -= weights[i - 1];
        }
    }

    return { maxValue: dp[n][capacity], items };
}

/**
 * Coin Change - minimum number of coins to make a given amount.
 *
 * dp[a] = minimum coins to make amount a.
 * dp[0] = 0, dp[a] = min over coins c <= a of dp[a - c] + 1.
 *
 * @param {Array<number>} coins
 * @param {number} amount
 * @returns {number} Minimum coins, or -1 if impossible.
 * @complexity Time O(amount * coins), Space O(amount)
 */
function coinChange(coins, amount) {
    const dp = new Array(amount + 1).fill(Infinity);
    dp[0] = 0;

    for (let a = 1; a <= amount; a++) {
        for (const coin of coins) {
            if (coin <= a) {
                dp[a] = Math.min(dp[a], dp[a - coin] + 1);
            }
        }
    }
    return dp[amount] === Infinity ? -1 : dp[amount];
}

/**
 * Longest Common Subsequence - length of the longest subsequence
 * common to two strings.
 *
 * dp[i][j] = LCS length of s1[0..i) and s2[0..j).
 * If s1[i-1] == s2[j-1]: dp[i][j] = dp[i-1][j-1] + 1
 * Otherwise:            dp[i][j] = max(dp[i-1][j], dp[i][j-1])
 *
 * @param {string} s1
 * @param {string} s2
 * @returns {number}
 * @complexity Time O(n*m), Space O(min(n, m))
 */
function longestCommonSubsequence(s1, s2) {
    const n = s1.length;
    const m = s2.length;

    // Use only two rows to save space
    let prev = new Array(m + 1).fill(0);
    let curr = new Array(m + 1).fill(0);

    for (let i = 1; i <= n; i++) {
        for (let j = 1; j <= m; j++) {
            if (s1[i - 1] === s2[j - 1]) {
                curr[j] = prev[j - 1] + 1;
            } else {
                curr[j] = Math.max(prev[j], curr[j - 1]);
            }
        }
        [prev, curr] = [curr, prev];
        curr.fill(0);
    }
    return prev[m];
}

/**
 * Longest Increasing Subsequence - length of the longest increasing
 * subsequence. Elements need not be contiguous.
 *
 * dp[i] = length of LIS ending at index i.
 *
 * @param {Array<number>} arr
 * @returns {{length: number, subsequence: Array<number>}}
 * @complexity Time O(n^2), Space O(n)
 */
function longestIncreasingSubsequence(arr) {
    const n = arr.length;
    if (n === 0) return { length: 0, subsequence: [] };

    const dp = new Array(n).fill(1);
    const prev = new Array(n).fill(-1);

    for (let i = 0; i < n; i++) {
        for (let j = 0; j < i; j++) {
            if (arr[j] < arr[i] && dp[j] + 1 > dp[i]) {
                dp[i] = dp[j] + 1;
                prev[i] = j;
            }
        }
    }

    // Reconstruct the subsequence
    let maxIndex = 0;
    for (let i = 1; i < n; i++) {
        if (dp[i] > dp[maxIndex]) maxIndex = i;
    }

    const subsequence = [];
    let idx = maxIndex;
    while (idx !== -1) {
        subsequence.unshift(arr[idx]);
        idx = prev[idx];
    }

    return { length: dp[maxIndex], subsequence };
}

export {
    fibonacci,
    fibonacciMemo,
    climbStairs,
    knapsack,
    coinChange,
    longestCommonSubsequence,
    longestIncreasingSubsequence,
};
