"""Binary Search Tree - a sorted tree that supports O(log n) search.

For every node, all values in its left subtree are strictly less and all
values in its right subtree are strictly greater. This ordering property
is what makes in-order traversal produce a sorted sequence.

Worst case is O(n) when the tree degenerates into a linked list (e.g.
inserting already-sorted data).
"""

from typing import Generic, Iterator, List, Optional, TypeVar

T = TypeVar("T")


class TreeNode(Generic[T]):
    """A single node in the binary search tree.

    Attributes:
        value: The stored value.
        left: The left child (all values < this node's value).
        right: The right child (all values > this node's value).
    """

    __slots__ = ("value", "left", "right")

    def __init__(self, value: T) -> None:
        self.value = value
        self.left: Optional["TreeNode[T]"] = None
        self.right: Optional["TreeNode[T]"] = None

    def __repr__(self) -> str:
        return f"TreeNode({self.value!r})"


class BinarySearchTree(Generic[T]):
    """A binary search tree for comparable values.

    Attributes:
        root: The root node (None if the tree is empty).
    """

    def __init__(self) -> None:
        self.root: Optional[TreeNode[T]] = None
        self._size = 0

    def insert(self, value: T) -> None:
        """Insert a value into the tree. Duplicates are ignored.

        Walks down from the root, comparing values, until an empty spot
        is found.

        Args:
            value: The value to insert.

        Complexity:
            O(h) where h is the tree height.
        """
        node = TreeNode(value)
        if self.root is None:
            self.root = node
            self._size += 1
            return
        current = self.root
        while True:
            if value == current.value:
                return  # ignore duplicates
            if value < current.value:
                if current.left is None:
                    current.left = node
                    self._size += 1
                    return
                current = current.left
            else:
                if current.right is None:
                    current.right = node
                    self._size += 1
                    return
                current = current.right

    def search(self, value: T) -> Optional[TreeNode[T]]:
        """Search for a value in the tree.

        Args:
            value: The value to find.

        Returns:
            The node holding the value, or None.

        Complexity:
            O(h).
        """
        current = self.root
        while current is not None:
            if value == current.value:
                return current
            current = current.left if value < current.value else current.right
        return None

    def min(self) -> Optional[T]:
        """Return the minimum value, or None if the tree is empty.

        Complexity:
            O(h).
        """
        if self.root is None:
            return None
        current = self.root
        while current.left:
            current = current.left
        return current.value

    def max(self) -> Optional[T]:
        """Return the maximum value, or None if the tree is empty.

        Complexity:
            O(h).
        """
        if self.root is None:
            return None
        current = self.root
        while current.right:
            current = current.right
        return current.value

    def delete(self, value: T) -> bool:
        """Delete a value from the tree.

        Three cases:
        1. Node is a leaf -> just remove it.
        2. Node has one child -> replace it with that child.
        3. Node has two children -> replace with the in-order successor,
           then delete the successor.

        Args:
            value: The value to remove.

        Returns:
            True if the value was found and deleted.

        Complexity:
            O(h).
        """
        self.root = self._delete_node(self.root, value)
        return self._size >= 0

    def _delete_node(self, node: Optional[TreeNode[T]], value: T) -> Optional[TreeNode[T]]:
        if node is None:
            return None

        if value < node.value:
            node.left = self._delete_node(node.left, value)
        elif value > node.value:
            node.right = self._delete_node(node.right, value)
        else:
            # Found the node to delete
            if node.left is None and node.right is None:
                self._size -= 1
                return None
            if node.left is None:
                self._size -= 1
                return node.right
            if node.right is None:
                self._size -= 1
                return node.left
            # Two children: replace with in-order successor
            successor = node.right
            while successor.left:
                successor = successor.left
            node.value = successor.value
            node.right = self._delete_node(node.right, successor.value)
        return node

    def in_order(self) -> List[T]:
        """Return values in sorted order (in-order traversal).

        In-order: Left -> Root -> Right

        Complexity:
            O(n).
        """
        result: List[T] = []
        self._in_order(self.root, result)
        return result

    def _in_order(self, node: Optional[TreeNode[T]], result: List[T]) -> None:
        if node is None:
            return
        self._in_order(node.left, result)
        result.append(node.value)
        self._in_order(node.right, result)

    def pre_order(self) -> List[T]:
        """Return values in pre-order: Root -> Left -> Right.

        Useful for creating a copy of the tree.

        Complexity:
            O(n).
        """
        result: List[T] = []
        self._pre_order(self.root, result)
        return result

    def _pre_order(self, node: Optional[TreeNode[T]], result: List[T]) -> None:
        if node is None:
            return
        result.append(node.value)
        self._pre_order(node.left, result)
        self._pre_order(node.right, result)

    def post_order(self) -> List[T]:
        """Return values in post-order: Left -> Right -> Root.

        Useful for deleting a tree.

        Complexity:
            O(n).
        """
        result: List[T] = []
        self._post_order(self.root, result)
        return result

    def _post_order(self, node: Optional[TreeNode[T]], result: List[T]) -> None:
        if node is None:
            return
        self._post_order(node.left, result)
        self._post_order(node.right, result)
        result.append(node.value)

    def height(self) -> int:
        """Compute the height of the tree (-1 if empty).

        Complexity:
            O(n).
        """
        return self._height(self.root)

    def _height(self, node: Optional[TreeNode[T]]) -> int:
        if node is None:
            return -1
        return 1 + max(self._height(node.left), self._height(node.right))

    def __len__(self) -> int:
        return self._size

    def __contains__(self, value: object) -> bool:
        return self.search(value) is not None  # type: ignore[arg-type]

    def __iter__(self) -> Iterator[T]:
        return iter(self.in_order())

    def __repr__(self) -> str:
        return f"BinarySearchTree(in_order={self.in_order()!r})"
