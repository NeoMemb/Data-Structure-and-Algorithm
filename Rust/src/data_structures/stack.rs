/// Stack - a Last-In-First-Out (LIFO) collection.
///
/// The top of the stack is the end of the `Vec`, because `push` and `pop`
/// on the end are amortised O(1), whereas doing so at the front would
/// require shifting every element (O(n)).
///
/// # Examples
///
/// ```
/// use dsa::data_structures::stack::Stack;
///
/// let mut stack = Stack::new();
/// stack.push(10);
/// stack.push(20);
/// assert_eq!(stack.pop(), Some(20));
/// assert_eq!(stack.peek(), Some(&10));
/// assert_eq!(stack.len(), 1);
/// ```

#[derive(Debug, Clone)]
pub struct Stack<T> {
    items: Vec<T>,
}

impl<T> Stack<T> {
    /// Create an empty stack.
    pub fn new() -> Self {
        Stack { items: Vec::new() }
    }

    /// Create a stack pre-filled with the given items.
    ///
    /// Items are pushed in order, so the last element of `items` ends up
    /// on top of the stack.
    pub fn from_items(items: Vec<T>) -> Self {
        Stack { items }
    }

    /// Push a value onto the top of the stack.
    ///
    /// Amortised O(1).
    pub fn push(&mut self, item: T) {
        self.items.push(item);
    }

    /// Remove and return the top value.
    ///
    /// Returns `None` when the stack is empty.
    /// O(1).
    pub fn pop(&mut self) -> Option<T> {
        self.items.pop()
    }

    /// Peek at the top value without removing it.
    ///
    /// O(1).
    pub fn peek(&self) -> Option<&T> {
        self.items.last()
    }

    /// Return the number of items.
    pub fn len(&self) -> usize {
        self.items.len()
    }

    /// Return `true` if the stack is empty.
    pub fn is_empty(&self) -> bool {
        self.items.is_empty()
    }

    /// Remove every item.
    pub fn clear(&mut self) {
        self.items.clear();
    }

    /// Return a copy of the contents, bottom first.
    pub fn to_vec(&self) -> Vec<&T> {
        self.items.iter().collect()
    }
}

impl<T> Default for Stack<T> {
    fn default() -> Self {
        Self::new()
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn push_pop_peek() {
        let mut s = Stack::new();
        s.push(1);
        s.push(2);
        assert_eq!(s.peek(), Some(&2));
        assert_eq!(s.pop(), Some(2));
        assert_eq!(s.pop(), Some(1));
        assert_eq!(s.pop(), None);
    }

    #[test]
    fn from_items() {
        let s = Stack::from_items(vec![10, 20, 30]);
        assert_eq!(s.peek(), Some(&30));
        assert_eq!(s.len(), 3);
    }

    #[test]
    fn empty() {
        let s: Stack<i32> = Stack::new();
        assert!(s.is_empty());
        assert_eq!(s.len(), 0);
    }
}
