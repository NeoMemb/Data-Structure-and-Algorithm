/// Queue - a First-In-First-Out (FIFO) collection.
///
/// Backed by a `VecDeque` so that both `enqueue` (push_back) and
/// `dequeue` (pop_front) are O(1). Using a plain `Vec` would make
/// `dequeue` O(n) because removing the front shifts every element.
///
/// # Examples
///
/// ```
/// use dsa::data_structures::queue::Queue;
///
/// let mut q = Queue::new();
/// q.enqueue("first");
/// q.enqueue("second");
/// assert_eq!(q.dequeue(), Some("first"));
/// assert_eq!(q.peek(), Some(&"second"));
/// ```

use std::collections::VecDeque;

#[derive(Debug, Clone)]
pub struct Queue<T> {
    items: VecDeque<T>,
}

impl<T> Queue<T> {
    /// Create an empty queue.
    pub fn new() -> Self {
        Queue {
            items: VecDeque::new(),
        }
    }

    /// Add an item to the back of the queue.
    ///
    /// O(1).
    pub fn enqueue(&mut self, item: T) {
        self.items.push_back(item);
    }

    /// Remove and return the item at the front.
    ///
    /// Returns `None` when the queue is empty. O(1).
    pub fn dequeue(&mut self) -> Option<T> {
        self.items.pop_front()
    }

    /// Peek at the front item without removing it.
    ///
    /// O(1).
    pub fn peek(&self) -> Option<&T> {
        self.items.front()
    }

    /// Return the number of items.
    pub fn len(&self) -> usize {
        self.items.len()
    }

    /// Return `true` if the queue is empty.
    pub fn is_empty(&self) -> bool {
        self.items.is_empty()
    }

    /// Remove every item.
    pub fn clear(&mut self) {
        self.items.clear();
    }

    /// Return a copy of the contents, front first.
    pub fn to_vec(&self) -> Vec<&T> {
        self.items.iter().collect()
    }
}

impl<T> Default for Queue<T> {
    fn default() -> Self {
        Self::new()
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn enqueue_dequeue() {
        let mut q = Queue::new();
        q.enqueue(1);
        q.enqueue(2);
        q.enqueue(3);
        assert_eq!(q.dequeue(), Some(1));
        assert_eq!(q.dequeue(), Some(2));
        assert_eq!(q.dequeue(), Some(3));
        assert_eq!(q.dequeue(), None);
    }

    #[test]
    fn peek() {
        let mut q = Queue::new();
        q.enqueue("hello");
        assert_eq!(q.peek(), Some(&"hello"));
        assert_eq!(q.len(), 1);
    }
}
