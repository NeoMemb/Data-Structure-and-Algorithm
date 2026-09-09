/// Dynamic Programming - solve problems by combining overlapping subproblems.

/// Fibonacci - bottom-up (tabulation) approach.
///
/// F(0)=0, F(1)=1, F(n)=F(n-1)+F(n-2).
///
/// # Complexity
/// - Time:  O(n)
/// - Space: O(1)
pub fn fibonacci(n: u64) -> u64 {
    if n == 0 {
        return 0;
    }
    if n == 1 {
        return 1;
    }
    let mut a = 0u64;
    let mut b = 1u64;
    for _ in 2..=n {
        let temp = b;
        b = a + b;
        a = temp;
    }
    b
}

/// Climbing Stairs - ways to climb n stairs taking 1 or 2 steps.
///
/// This is Fibonacci in disguise: ways(n) = ways(n-1) + ways(n-2).
///
/// # Complexity
/// - Time:  O(n)
/// - Space: O(1)
pub fn climb_stairs(n: u32) -> u64 {
    match n {
        0 => 0,
        1 => 1,
        2 => 2,
        _ => {
            let mut prev = 1u64;
            let mut curr = 2u64;
            for _ in 3..=n {
                let temp = curr;
                curr = prev + curr;
                prev = temp;
            }
            curr
        }
    }
}

/// Knapsack 0/1 - maximize value given a weight capacity.
///
/// Bottom-up DP. For each item decide: skip or take, whichever gives
/// more value.
///
/// # Complexity
/// - Time:  O(n * capacity)
/// - Space: O(n * capacity)
pub fn knapsack(capacity: usize, weights: &[usize], values: &[usize]) -> u64 {
    let n = weights.len();
    if n == 0 || capacity == 0 {
        return 0;
    }

    let mut dp = vec![vec![0u64; capacity + 1]; n + 1];

    for i in 1..=n {
        for w in 0..=capacity {
            if weights[i - 1] <= w {
                dp[i][w] = dp[i - 1][w].max(values[i - 1] as u64 + dp[i - 1][w - weights[i - 1]]);
            } else {
                dp[i][w] = dp[i - 1][w];
            }
        }
    }
    dp[n][capacity]
}

/// Coin Change - minimum number of coins to make an amount.
///
/// Returns -1 (as i64) if the amount cannot be made.
///
/// # Complexity
/// - Time:  O(amount * coins)
/// - Space: O(amount)
pub fn coin_change(coins: &[i64], amount: i64) -> i64 {
    if amount < 0 {
        return -1;
    }
    let amount = amount as usize;
    let mut dp = vec![i64::MAX; amount + 1];
    dp[0] = 0;

    for a in 1..=amount {
        for &coin in coins {
            if coin <= a as i64 && dp[a - coin as usize] != i64::MAX {
                dp[a] = dp[a].min(dp[a - coin as usize] + 1);
            }
        }
    }
    if dp[amount] == i64::MAX { -1 } else { dp[amount] }
}

/// Longest Common Subsequence - LCS length of two strings.
///
/// # Complexity
/// - Time:  O(n * m)
/// - Space: O(min(n, m))
pub fn longest_common_subsequence(s1: &str, s2: &str) -> usize {
    let s1: Vec<char> = s1.chars().collect();
    let s2: Vec<char> = s2.chars().collect();
    let n = s1.len();
    let m = s2.len();
    if n == 0 || m == 0 {
        return 0;
    }

    let mut prev = vec![0usize; m + 1];
    for i in 1..=n {
        let mut curr = vec![0usize; m + 1];
        for j in 1..=m {
            if s1[i - 1] == s2[j - 1] {
                curr[j] = prev[j - 1] + 1;
            } else {
                curr[j] = prev[j].max(curr[j - 1]);
            }
        }
        prev = curr;
    }
    prev[m]
}

/// Longest Increasing Subsequence - length of the LIS.
///
/// # Complexity
/// - Time:  O(n^2)
/// - Space: O(n)
pub fn longest_increasing_subsequence(arr: &[i32]) -> usize {
    let n = arr.len();
    if n == 0 {
        return 0;
    }
    let mut dp = vec![1usize; n];
    for i in 0..n {
        for j in 0..i {
            if arr[j] < arr[i] && dp[j] + 1 > dp[i] {
                dp[i] = dp[j] + 1;
            }
        }
    }
    *dp.iter().max().unwrap()
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_fibonacci() {
        assert_eq!(fibonacci(0), 0);
        assert_eq!(fibonacci(1), 1);
        assert_eq!(fibonacci(10), 55);
    }

    #[test]
    fn test_climb_stairs() {
        assert_eq!(climb_stairs(3), 3);
        assert_eq!(climb_stairs(4), 5);
    }

    #[test]
    fn test_knapsack() {
        let weights = [1, 3, 4, 5];
        let values = [1, 4, 5, 7];
        assert_eq!(knapsack(7, &weights, &values), 9);
    }
}
