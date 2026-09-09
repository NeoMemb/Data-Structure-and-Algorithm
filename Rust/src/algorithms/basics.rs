/// Basic algorithms - the foundation for everything that follows.

/// Compute n! iteratively.
///
/// The factorial of n (written n!) is the product of all positive integers
/// up to n. 0! = 1 by definition.
///
/// # Complexity
/// - Time:  O(n)
/// - Space: O(1)
pub fn factorial(n: u64) -> u64 {
    (1..=n).product()
}

/// Compute the n-th Fibonacci number (0-indexed).
///
/// F(0) = 0, F(1) = 1, F(n) = F(n-1) + F(n-2).
///
/// # Complexity
/// - Time:  O(n)
/// - Space: O(1)
pub fn fibonacci(n: u32) -> u64 {
    if n == 0 {
        return 0;
    }
    let mut a: u64 = 0;
    let mut b: u64 = 1;
    for _ in 1..n {
        let temp = b;
        b = a + b;
        a = temp;
    }
    b
}

/// Check whether `n` is a prime number.
///
/// Tests divisibility up to sqrt(n). Skips even numbers after checking 2.
///
/// # Complexity
/// - Time:  O(sqrt(n))
/// - Space: O(1)
pub fn is_prime(n: u64) -> bool {
    if n < 2 {
        return false;
    }
    if n < 4 {
        return true;
    }
    if n % 2 == 0 || n % 3 == 0 {
        return false;
    }
    let mut i = 5;
    while i * i <= n {
        if n % i == 0 || n % (i + 2) == 0 {
            return false;
        }
        i += 6;
    }
    true
}

/// Check whether `n` is a power of two.
///
/// Uses the bit trick: a power of two has exactly one 1-bit.
/// `n & (n - 1) == 0` for all such values.
///
/// # Complexity
/// - Time:  O(1)
/// - Space: O(1)
pub fn is_power_of_two(n: u64) -> bool {
    n > 0 && (n & (n - 1)) == 0
}

/// Binary search on a sorted slice.
///
/// Returns the index of `target`, or `None` if not found.
///
/// # Complexity
/// - Time:  O(log n)
/// - Space: O(1)
pub fn binary_search(arr: &[i32], target: i32) -> Option<usize> {
    let mut low = 0usize;
    let mut high = arr.len().saturating_sub(1);
    while low <= high {
        let mid = low + (high - low) / 2;
        match arr[mid].cmp(&target) {
            std::cmp::Ordering::Equal => return Some(mid),
            std::cmp::Ordering::Less => low = mid + 1,
            std::cmp::Ordering::Greater => {
                if mid == 0 {
                    break;
                }
                high = mid - 1;
            }
        }
    }
    None
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_factorial() {
        assert_eq!(factorial(0), 1);
        assert_eq!(factorial(1), 1);
        assert_eq!(factorial(5), 120);
        assert_eq!(factorial(10), 3628800);
    }

    #[test]
    fn test_fibonacci() {
        assert_eq!(fibonacci(0), 0);
        assert_eq!(fibonacci(1), 1);
        assert_eq!(fibonacci(6), 8);
        assert_eq!(fibonacci(10), 55);
    }

    #[test]
    fn test_is_prime() {
        assert!(!is_prime(0));
        assert!(!is_prime(1));
        assert!(is_prime(2));
        assert!(is_prime(13));
        assert!(!is_prime(15));
        assert!(is_prime(97));
    }

    #[test]
    fn test_is_power_of_two() {
        assert!(!is_power_of_two(0));
        assert!(is_power_of_two(1));
        assert!(is_power_of_two(2));
        assert!(is_power_of_two(8));
        assert!(!is_power_of_two(6));
    }

    #[test]
    fn test_binary_search() {
        let arr = [1, 3, 5, 7, 9, 11];
        assert_eq!(binary_search(&arr, 7), Some(3));
        assert_eq!(binary_search(&arr, 4), None);
    }
}
