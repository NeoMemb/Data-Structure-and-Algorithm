/// Binary Search Tree - a sorted tree that supports O(log n) search.
///
/// For every node, all values in its left subtree are strictly less and
/// all values in its right subtree are strictly greater.
///
/// Worst case is O(n) when the tree degenerates into a linked list.
///
/// # Examples
///
/// ```
/// use dsa::data_structures::binary_search_tree::BinarySearchTree;
///
/// let mut bst = BinarySearchTree::new();
/// bst.insert(8);
/// bst.insert(3);
/// bst.insert(10);
/// assert!(bst.search(&3).is_some());
/// assert_eq!(bst.in_order(), vec![3, 8, 10]);
/// ```

#[derive(Debug, Clone)]
struct TreeNode<T> {
    value: T,
    left: Option<Box<TreeNode<T>>>,
    right: Option<Box<TreeNode<T>>>,
}

impl<T: Ord> TreeNode<T> {
    fn new(value: T) -> Self {
        TreeNode {
            value,
            left: None,
            right: None,
        }
    }
}

#[derive(Debug, Clone)]
pub struct BinarySearchTree<T: Ord> {
    root: Option<Box<TreeNode<T>>>,
    size: usize,
}

impl<T: Ord + Clone> BinarySearchTree<T> {
    /// Create an empty BST.
    pub fn new() -> Self {
        BinarySearchTree { root: None, size: 0 }
    }

    /// Insert a value. Duplicates are ignored.
    ///
    /// O(h) where h is the tree height.
    pub fn insert(&mut self, value: T) {
        let node = Box::new(TreeNode::new(value));
        match self.root {
            None => {
                self.root = Some(node);
                self.size += 1;
            }
            Some(ref mut root) => Self::insert_at(root, node, &mut self.size),
        }
    }

    fn insert_at(current: &mut Box<TreeNode<T>>, node: Box<TreeNode<T>>, size: &mut usize) {
        if node.value < current.value {
            match current.left {
                None => {
                    current.left = Some(node);
                    *size += 1;
                }
                Some(ref mut left) => Self::insert_at(left, node, size),
            }
        } else if node.value > current.value {
            match current.right {
                None => {
                    current.right = Some(node);
                    *size += 1;
                }
                Some(ref mut right) => Self::insert_at(right, node, size),
            }
        }
        // Duplicate: do nothing
    }

    /// Search for a value, returning it for convenience.
    ///
    /// O(h).
    pub fn search(&self, value: &T) -> Option<T> {
        let mut current = self.root.as_deref();
        while let Some(node) = current {
            match value.cmp(&node.value) {
                std::cmp::Ordering::Equal => return Some(node.value.clone()),
                std::cmp::Ordering::Less => current = node.left.as_deref(),
                std::cmp::Ordering::Greater => current = node.right.as_deref(),
            }
        }
        None
    }

    /// Return values in sorted order (in-order traversal).
    ///
    /// O(n).
    pub fn in_order(&self) -> Vec<T> {
        let mut result = Vec::new();
        Self::in_order_traverse(self.root.as_deref(), &mut result);
        result
    }

    fn in_order_traverse(node: Option<&TreeNode<T>>, result: &mut Vec<T>) {
        if let Some(n) = node {
            Self::in_order_traverse(n.left.as_deref(), result);
            result.push(n.value.clone());
            Self::in_order_traverse(n.right.as_deref(), result);
        }
    }

    /// Return values in pre-order: Root -> Left -> Right.
    pub fn pre_order(&self) -> Vec<T> {
        let mut result = Vec::new();
        Self::pre_order_traverse(self.root.as_deref(), &mut result);
        result
    }

    fn pre_order_traverse(node: Option<&TreeNode<T>>, result: &mut Vec<T>) {
        if let Some(n) = node {
            result.push(n.value.clone());
            Self::pre_order_traverse(n.left.as_deref(), result);
            Self::pre_order_traverse(n.right.as_deref(), result);
        }
    }

    /// Return values in post-order: Left -> Right -> Root.
    pub fn post_order(&self) -> Vec<T> {
        let mut result = Vec::new();
        Self::post_order_traverse(self.root.as_deref(), &mut result);
        result
    }

    fn post_order_traverse(node: Option<&TreeNode<T>>, result: &mut Vec<T>) {
        if let Some(n) = node {
            Self::post_order_traverse(n.left.as_deref(), result);
            Self::post_order_traverse(n.right.as_deref(), result);
            result.push(n.value.clone());
        }
    }

    /// Compute the height (-1 if empty).
    pub fn height(&self) -> i32 {
        Self::node_height(self.root.as_deref())
    }

    fn node_height(node: Option<&TreeNode<T>>) -> i32 {
        match node {
            None => -1,
            Some(n) => 1 + std::cmp::max(
                Self::node_height(n.left.as_deref()),
                Self::node_height(n.right.as_deref()),
            ),
        }
    }

    /// Return the number of nodes.
    pub fn len(&self) -> usize {
        self.size
    }

    /// Return true if the tree is empty.
    pub fn is_empty(&self) -> bool {
        self.size == 0
    }
}

impl<T: Ord + Clone> Default for BinarySearchTree<T> {
    fn default() -> Self {
        Self::new()
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn insert_and_in_order() {
        let mut bst = BinarySearchTree::new();
        bst.insert(8);
        bst.insert(3);
        bst.insert(10);
        bst.insert(1);
        bst.insert(6);
        assert_eq!(bst.in_order(), vec![1, 3, 6, 8, 10]);
    }

    #[test]
    fn search() {
        let mut bst = BinarySearchTree::new();
        bst.insert(5);
        assert_eq!(bst.search(&5), Some(5));
        assert_eq!(bst.search(&99), None);
    }

    #[test]
    fn height() {
        let mut bst = BinarySearchTree::new();
        assert_eq!(bst.height(), -1);
        bst.insert(1);
        assert_eq!(bst.height(), 0);
        bst.insert(2);
        bst.insert(3);
        assert_eq!(bst.height(), 2);
    }
}
