/// Sorting algorithms - a collection of classic comparison-based sorts.

/// Bubble Sort - repeatedly swap adjacent elements that are out of order.
///
/// After each pass the largest unsorted element "bubbles up" to its
/// final position. The inner loop shrinks because the tail is sorted.
///
/// # Complexity
/// - Time:  O(n^2) worst/average, O(n) best (already sorted).
/// - Space: O(n) for the output.
pub fn bubble_sort(arr: &[i32]) -> Vec<i32> {
    let mut a: Vec<i32> = arr.to_vec();
    let n = a.len();
    for i in 0..n.saturating_sub(1) {
        let mut swapped = false;
        for j in 0..n - 1 - i {
            if a[j] > a[j + 1] {
                a.swap(j, j + 1);
                swapped = true;
            }
        }
        if !swapped {
            break;
        }
    }
    a
}

/// Selection Sort - find the minimum and put it at the front.
///
/// Divides the list into sorted (left) and unsorted (right) regions.
///
/// # Complexity
/// - Time:  O(n^2) in all cases.
/// - Space: O(n) for the output.
pub fn selection_sort(arr: &[i32]) -> Vec<i32> {
    let mut a: Vec<i32> = arr.to_vec();
    let n = a.len();
    for i in 0..n.saturating_sub(1) {
        let mut min_idx = i;
        for j in i + 1..n {
            if a[j] < a[min_idx] {
                min_idx = j;
            }
        }
        if min_idx != i {
            a.swap(i, min_idx);
        }
    }
    a
}

/// Insertion Sort - build the sorted list one element at a time.
///
/// Like sorting a hand of playing cards.
///
/// # Complexity
/// - Time:  O(n^2) worst/average, O(n) best.
/// - Space: O(n) for the output.
pub fn insertion_sort(arr: &[i32]) -> Vec<i32> {
    let mut a: Vec<i32> = arr.to_vec();
    for i in 1..a.len() {
        let key = a[i];
        let mut j = i as i32 - 1;
        while j >= 0 && a[j as usize] > key {
            a[(j + 1) as usize] = a[j as usize];
            j -= 1;
        }
        a[(j + 1) as usize] = key;
    }
    a
}

/// Merge Sort - divide and conquer.
///
/// Stable sort: equal elements keep their original relative order.
///
/// # Complexity
/// - Time:  O(n log n) in all cases.
/// - Space: O(n).
pub fn merge_sort(arr: &[i32]) -> Vec<i32> {
    if arr.len() <= 1 {
        return arr.to_vec();
    }
    let mid = arr.len() / 2;
    let left = merge_sort(&arr[..mid]);
    let right = merge_sort(&arr[mid..]);
    merge(&left, &right)
}

fn merge(left: &[i32], right: &[i32]) -> Vec<i32> {
    let mut result = Vec::with_capacity(left.len() + right.len());
    let (mut i, mut j) = (0, 0);
    while i < left.len() && j < right.len() {
        if left[i] <= right[j] {
            result.push(left[i]);
            i += 1;
        } else {
            result.push(right[j]);
            j += 1;
        }
    }
    result.extend_from_slice(&left[i..]);
    result.extend_from_slice(&right[j..]);
    result
}

/// Quick Sort - divide and conquer with in-place partitioning.
///
/// Not stable. Uses the last element as pivot (Lomuto scheme).
///
/// # Complexity
/// - Time:  O(n log n) average, O(n^2) worst.
/// - Space: O(n) for the copy, O(log n) stack.
pub fn quick_sort(arr: &[i32]) -> Vec<i32> {
    let mut a: Vec<i32> = arr.to_vec();
    let n = a.len();
    if n > 1 {
        quick_sort_in_place(&mut a, 0, n - 1);
    }
    a
}

fn quick_sort_in_place(arr: &mut [i32], low: usize, high: usize) {
    if low < high {
        let p = partition(arr, low, high);
        if p > 0 {
            quick_sort_in_place(arr, low, p - 1);
        }
        quick_sort_in_place(arr, p + 1, high);
    }
}

fn partition(arr: &mut [i32], low: usize, high: usize) -> usize {
    let pivot = arr[high];
    let mut i = low as isize - 1;
    for j in low..high {
        if arr[j] <= pivot {
            i += 1;
            arr.swap(i as usize, j);
        }
    }
    arr.swap((i + 1) as usize, high);
    (i + 1) as usize
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn all_sorts() {
        let input = [38, 27, 43, 3, 9, 82, 10];
        let expected = vec![3, 9, 10, 27, 38, 43, 82];
        assert_eq!(bubble_sort(&input), expected);
        assert_eq!(selection_sort(&input), expected);
        assert_eq!(insertion_sort(&input), expected);
        assert_eq!(merge_sort(&input), expected);
        assert_eq!(quick_sort(&input), expected);
    }
}
