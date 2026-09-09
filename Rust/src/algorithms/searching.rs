/// Searching algorithms - techniques for locating elements.

/// Linear Search - check every element one by one.
///
/// Works on any slice, sorted or not.
///
/// # Complexity
/// - Time:  O(n)
/// - Space: O(1)
pub fn linear_search<T: PartialEq>(arr: &[T], target: &T) -> Option<usize> {
    arr.iter().position(|x| x == target)
}

/// Binary Search on a sorted slice.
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

/// Find the first occurrence of target in a sorted slice with duplicates.
///
/// # Complexity
/// - Time:  O(log n)
/// - Space: O(1)
pub fn first_occurrence(arr: &[i32], target: i32) -> Option<usize> {
    let mut low = 0usize;
    let mut high = arr.len().saturating_sub(1);
    let mut result = None;
    while low <= high {
        let mid = low + (high - low) / 2;
        match arr[mid].cmp(&target) {
            std::cmp::Ordering::Equal => {
                result = Some(mid);
                if mid == 0 {
                    break;
                }
                high = mid - 1;
            }
            std::cmp::Ordering::Less => low = mid + 1,
            std::cmp::Ordering::Greater => {
                if mid == 0 {
                    break;
                }
                high = mid - 1;
            }
        }
    }
    result
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_linear_search() {
        assert_eq!(linear_search(&[10, 20, 30], &20), Some(1));
        assert_eq!(linear_search(&[10, 20, 30], &99), None);
    }

    #[test]
    fn test_binary_search() {
        assert_eq!(binary_search(&[1, 3, 5, 7, 9], 7), Some(3));
        assert_eq!(binary_search(&[1, 3, 5, 7, 9], 4), None);
    }

    #[test]
    fn test_first_occurrence() {
        assert_eq!(first_occurrence(&[1, 2, 2, 2, 3], 2), Some(1));
        assert_eq!(first_occurrence(&[1, 2, 2, 2, 3], 4), None);
    }
}
