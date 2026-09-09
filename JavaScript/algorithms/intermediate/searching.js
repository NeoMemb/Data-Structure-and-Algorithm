/**
 * Searching algorithms - techniques for locating elements.
 *
 * @module searching
 * @author Ariori Abdulrafiu
 * @version 1.0
 * @since 2.0.0
 */

/**
 * Linear Search - check every element one by one.
 *
 * Works on any array, sorted or not. Returns the first match.
 *
 * @param {Array} arr
 * @param {*} target
 * @returns {number} Index of target, or -1 if not found.
 * @complexity Time O(n), Space O(1)
 */
function linearSearch(arr, target) {
    for (let i = 0; i < arr.length; i++) {
        if (arr[i] === target) return i;
    }
    return -1;
}

/**
 * Binary Search - repeatedly halve a sorted array.
 *
 * Compares the target to the middle element: if equal, return the index;
 * if smaller, search the left half; otherwise the right half.
 *
 * @param {Array<number>} arr  A sorted array.
 * @param {number} target
 * @returns {number} Index of target, or -1 if not found.
 * @complexity Time O(log n), Space O(1)
 */
function binarySearch(arr, target) {
    let low = 0;
    let high = arr.length - 1;

    while (low <= high) {
        const mid = Math.floor((low + high) / 2);
        if (arr[mid] === target) return mid;
        if (arr[mid] < target) {
            low = mid + 1;
        } else {
            high = mid - 1;
        }
    }
    return -1;
}

/**
 * Binary Search (recursive variant).
 *
 * Same logic as iterative but uses the call stack to track the range.
 *
 * @param {Array<number>} arr  A sorted array.
 * @param {number} target
 * @param {number} low
 * @param {number} high
 * @returns {number} Index of target, or -1 if not found.
 * @complexity Time O(log n), Space O(log n)
 */
function binarySearchRecursive(arr, target, low = 0, high = arr.length - 1) {
    if (low > high) return -1;

    const mid = Math.floor((low + high) / 2);
    if (arr[mid] === target) return mid;
    if (arr[mid] < target) {
        return binarySearchRecursive(arr, target, mid + 1, high);
    }
    return binarySearchRecursive(arr, target, low, mid - 1);
}

/**
 * Find the first occurrence of target in a sorted array with duplicates.
 *
 * @param {Array<number>} arr  A sorted array.
 * @param {number} target
 * @returns {number} Index of the first occurrence, or -1.
 * @complexity Time O(log n), Space O(1)
 */
function firstOccurrence(arr, target) {
    let low = 0;
    let high = arr.length - 1;
    let result = -1;

    while (low <= high) {
        const mid = Math.floor((low + high) / 2);
        if (arr[mid] === target) {
            result = mid;
            high = mid - 1; // keep searching left
        } else if (arr[mid] < target) {
            low = mid + 1;
        } else {
            high = mid - 1;
        }
    }
    return result;
}

export { linearSearch, binarySearch, binarySearchRecursive, firstOccurrence };
