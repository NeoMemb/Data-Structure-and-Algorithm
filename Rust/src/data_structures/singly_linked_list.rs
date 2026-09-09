/// Singly Linked List - values in nodes, each pointing to the next.
///
/// Maintains `head` and `tail` pointers so that both `prepend` and
/// `append` are O(1). The tail pointer exists purely for that reason;
/// without it, every append would have to walk the entire list.
///
/// # Examples
///
/// ```
/// use dsa::data_structures::singly_linked_list::SinglyLinkedList;
///
/// let mut list = SinglyLinkedList::new();
/// list.prepend(1);
/// list.append(2);
/// list.append(3);
/// assert_eq!(list.len(), 3);
/// assert_eq!(list.pop_front(), Some(1));
/// assert_eq!(list.pop_front(), Some(2));
/// ```

#[derive(Debug, Clone)]
struct Node<T> {
    data: T,
    next: Option<Box<Node<T>>>,
}

impl<T> Node<T> {
    fn new(data: T) -> Self {
        Node { data, next: None }
    }
}

#[derive(Debug, Clone)]
pub struct SinglyLinkedList<T> {
    head: Option<Box<Node<T>>>,
    tail: Option<*mut Node<T>>,
    count: usize,
}

impl<T> SinglyLinkedList<T> {
    /// Create an empty linked list.
    pub fn new() -> Self {
        SinglyLinkedList {
            head: None,
            tail: None,
            count: 0,
        }
    }

    /// Insert a value at the front.
    ///
    /// O(1).
    pub fn prepend(&mut self, data: T) {
        let mut new_node = Box::new(Node::new(data));
        new_node.next = self.head.take();
        if self.tail.is_none() {
            self.tail = Some(&mut *new_node as *mut Node<T>);
        }
        self.head = Some(new_node);
        self.count += 1;
    }

    /// Insert a value at the end.
    ///
    /// O(1) thanks to the tail pointer.
    pub fn append(&mut self, data: T) {
        let new_node = Box::new(Node::new(data));
        let raw = Box::into_raw(new_node);

        if let Some(tail) = self.tail {
            unsafe {
                (*tail).next = Some(Box::from_raw(raw));
            }
        } else {
            self.head = Some(unsafe { Box::from_raw(raw) });
        }
        // Update tail to point at the new node
        if let Some(ref mut head_node) = self.head {
            let mut current: &mut Node<T> = head_node;
            while let Some(ref mut next) = current.next {
                current = next;
            }
            self.tail = Some(current as *mut Node<T>);
        }
        self.count += 1;
    }

    /// Remove and return the value at the front.
    ///
    /// Returns `None` if the list is empty. O(1).
    pub fn pop_front(&mut self) -> Option<T> {
        let mut head = self.head.take()?;
        self.head = head.next.take();

        if self.head.is_none() {
            self.tail = None;
        }

        self.count -= 1;
        Some(head.data)
    }

    /// Find the first node holding `data`.
    ///
    /// O(n).
    pub fn find(&self, data: &T) -> Option<&T>
    where
        T: PartialEq,
    {
        let mut current = self.head.as_deref();
        while let Some(node) = current {
            if node.data == *data {
                return Some(&node.data);
            }
            current = node.next.as_deref();
        }
        None
    }

    /// Return `true` if the list contains `data`.
    pub fn contains(&self, data: &T) -> bool
    where
        T: PartialEq,
    {
        self.find(data).is_some()
    }

    /// Return the number of nodes.
    pub fn len(&self) -> usize {
        self.count
    }

    /// Return `true` if the list is empty.
    pub fn is_empty(&self) -> bool {
        self.count == 0
    }

    /// Remove every node.
    pub fn clear(&mut self) {
        self.head = None;
        self.tail = None;
        self.count = 0;
    }

    /// Return the values as a Vec, head first.
    pub fn to_vec(&self) -> Vec<&T> {
        let mut result = Vec::with_capacity(self.count);
        let mut current = self.head.as_deref();
        while let Some(node) = current {
            result.push(&node.data);
            current = node.next.as_deref();
        }
        result
    }
}

impl<T> Default for SinglyLinkedList<T> {
    fn default() -> Self {
        Self::new()
    }
}

impl<T: std::fmt::Display> std::fmt::Display for SinglyLinkedList<T> {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        let mut current = self.head.as_deref();
        let mut first = true;
        while let Some(node) = current {
            if !first {
                write!(f, " -> ")?;
            }
            write!(f, "{}", node.data)?;
            first = false;
            current = node.next.as_deref();
        }
        write!(f, " -> None")
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn prepend_and_append() {
        let mut list = SinglyLinkedList::new();
        list.prepend(2);
        list.prepend(1);
        list.append(3);
        assert_eq!(list.to_vec(), vec![&1, &2, &3]);
    }

    #[test]
    fn pop_front() {
        let mut list = SinglyLinkedList::new();
        list.append(10);
        list.append(20);
        assert_eq!(list.pop_front(), Some(10));
        assert_eq!(list.pop_front(), Some(20));
        assert_eq!(list.pop_front(), None);
    }

    #[test]
    fn find_and_contains() {
        let mut list = SinglyLinkedList::new();
        list.append("a");
        list.append("b");
        list.append("c");
        assert!(list.contains(&"b"));
        assert!(!list.contains(&"z"));
        assert_eq!(list.find(&"c"), Some(&"c"));
    }
}
