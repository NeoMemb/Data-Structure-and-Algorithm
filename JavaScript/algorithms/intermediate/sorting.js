/**
 * Sorting algorithms - a collection of classic comparison-based sorts.
 *
 * Every function takes an array and returns a *new* sorted array, leaving
 * the original untouched. This avoids accidental mutation and makes
 * testing easier.
 *
 * @module sorting
 * @author Ariori Abdulrafiu
 * @version 1.0
 * @since 2.0.0
 */

/**
 * Bubble Sort - repeatedly swap adjacent elements that are out of order.
 *
 * After each pass the largest unsorted element "bubbles up" to its final
 * position. The inner loop shrinks by one each time because the tail is
 * already sorted.
 *
 * @param {Array<number>} arr
 * @returns {Array<number>} A new sorted array.
 * @complexity Time O(n^2), Space O(n) (copy)
 */
function bubbleSort(arr) {
    const a = [...arr];
    const n = a.length;
    for (let i = 0; i < n - 1; i++) {
        let swapped = false;
        for (let j = 0; j < n - 1 - i; j++) {
            if (a[j] > a[j + 1]) {
                [a[j], a[j + 1]] = [a[j + 1], a[j]];
                swapped = true;
            }
        }
        // Early exit: if nothing was swapped, the array is sorted
        if (!swapped) break;
    }
    return a;
}

/**
 * Selection Sort - find the minimum and put it at the front.
 *
 * Divides the array into sorted (left) and unsorted (right) regions.
 * Each pass scans the unsorted region for the minimum and swaps it
 * into the first unsorted position.
 *
 * @param {Array<number>} arr
 * @returns {Array<number>} A new sorted array.
 * @complexity Time O(n^2), Space O(n) (copy)
 */
function selectionSort(arr) {
    const a = [...arr];
    const n = a.length;
    for (let i = 0; i < n - 1; i++) {
        let minIndex = i;
        for (let j = i + 1; j < n; j++) {
            if (a[j] < a[minIndex]) {
                minIndex = j;
            }
        }
        if (minIndex !== i) {
            [a[i], a[minIndex]] = [a[minIndex], a[i]];
        }
    }
    return a;
}

/**
 * Insertion Sort - build the sorted array one element at a time.
 *
 * Like sorting a hand of playing cards: pick up the next card and slide
 * it into its correct position among the cards already held.
 *
 * @param {Array<number>} arr
 * @returns {Array<number>} A new sorted array.
 * @complexity Time O(n^2) worst/avg, O(n) best; Space O(n) (copy)
 */
function insertionSort(arr) {
    const a = [...arr];
    for (let i = 1; i < a.length; i++) {
        const key = a[i];
        let j = i - 1;
        while (j >= 0 && a[j] > key) {
            a[j + 1] = a[j];
            j--;
        }
        a[j + 1] = key;
    }
    return a;
}

/**
 * Merge Sort - divide and conquer.
 *
 * Splits the array in half recursively until single elements remain,
 * then merges sorted halves back together. The merge step is where
 * the real work happens: it compares the front of each half and
 * takes the smaller element.
 *
 * Stable: equal elements keep their original relative order.
 *
 * @param {Array<number>} arr
 * @returns {Array<number>} A new sorted array.
 * @complexity Time O(n log n), Space O(n)
 */
function mergeSort(arr) {
    if (arr.length <= 1) return [...arr];

    const mid = Math.floor(arr.length / 2);
    const left = mergeSort(arr.slice(0, mid));
    const right = mergeSort(arr.slice(mid));

    return merge(left, right);
}

/**
 * Merge two sorted arrays into one sorted array.
 *
 * @param {Array<number>} left
 * @param {Array<number>} right
 * @returns {Array<number>}
 * @complexity O(n + m)
 * @private
 */
function merge(left, right) {
    const result = [];
    let i = 0;
    let j = 0;

    while (i < left.length && j < right.length) {
        if (left[i] <= right[j]) {
            result.push(left[i]);
            i++;
        } else {
            result.push(right[j]);
            j++;
        }
    }

    return result.concat(left.slice(i), right.slice(j));
}

/**
 * Quick Sort - divide and conquer with in-place partitioning.
 *
 * Picks a pivot and partitions the array so that all elements less than
 * the pivot come before it and all greater come after. Then recursively
 * sorts the two partitions.
 *
 * Not stable. Average O(n log n), worst O(n^2) when the pivot is always
 * the smallest or largest element (already sorted input).
 *
 * @param {Array<number>} arr
 * @returns {Array<number>} A new sorted array.
 * @complexity Time O(n log n) average, O(n^2) worst; Space O(log n) stack
 */
function quickSort(arr) {
    if (arr.length <= 1) return [...arr];

    const a = [...arr];
    _quickSort(a, 0, a.length - 1);
    return a;
}

/**
 * @private
 */
function _quickSort(arr, low, high) {
    if (low < high) {
        const pivotIndex = partition(arr, low, high);
        _quickSort(arr, low, pivotIndex - 1);
        _quickSort(arr, pivotIndex + 1, high);
    }
}

/**
 * Partition using the last element as pivot (Lomuto scheme).
 *
 * @param {Array<number>} arr
 * @param {number} low
 * @param {number} high
 * @returns {number} Final position of the pivot.
 * @complexity O(n)
 * @private
 */
function partition(arr, low, high) {
    const pivot = arr[high];
    let i = low - 1;

    for (let j = low; j < high; j++) {
        if (arr[j] <= pivot) {
            i++;
            [arr[i], arr[j]] = [arr[j], arr[i]];
        }
    }
    [arr[i + 1], arr[high]] = [arr[high], arr[i + 1]];
    return i + 1;
}

export { bubbleSort, selectionSort, insertionSort, mergeSort, quickSort };
