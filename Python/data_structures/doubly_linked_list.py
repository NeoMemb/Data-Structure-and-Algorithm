"""Doubly linked list - each node points both forwards and backwards."""

from typing import Generic, Iterator, List, Optional, TypeVar

T = TypeVar("T")


class Node(Generic[T]):
    """A node holding a value plus links to both neighbours.

    Attributes:
        data: The data stored in the node.
        prev_node: A pointer to the previous node, or None at the head.
        next_node: A pointer to the next node, or None at the tail.
    """

    __slots__ = ("data", "prev_node", "next_node")

    def __init__(
        self,
        data: T,
        prev_node: Optional["Node[T]"] = None,
        next_node: Optional["Node[T]"] = None,
    ) -> None:
        self.data = data
        self.prev_node = prev_node
        self.next_node = next_node

    def __repr__(self) -> str:
        return "<Node data: %s>" % self.data


class DoublyLinkedList(Generic[T]):
    """A linked list that can be walked in either direction.

    The extra ``prev_node`` pointer costs one reference per node, and buys two
    things a singly linked list cannot do: backwards iteration, and removal of
    a known node in O(1) - there is no need to re-walk the list to find that
    node's predecessor. That second property is what makes this the backing
    structure for an LRU cache.

    Attributes:
        head: The first node of the list.
        tail: The last node of the list.
    """

    def __init__(self, items: Optional[List[T]] = None) -> None:
        """Initialise the list, optionally from an existing iterable.

        Args:
            items: Seed values, appended left to right.
        """
        self.head: Optional[Node[T]] = None
        self.tail: Optional[Node[T]] = None
        self.__count = 0
        for item in items or []:
            self.append(item)

    def is_empty(self) -> bool:
        """Return True if the list holds no nodes."""
        return self.head is None

    def prepend(self, data: T) -> Node[T]:
        """Insert a value at the front of the list.

        Args:
            data: The value to insert.

        Returns:
            The newly created node.

        Complexity:
            O(1).
        """
        new_node = Node(data, next_node=self.head)
        if self.head is None:
            self.tail = new_node
        else:
            self.head.prev_node = new_node
        self.head = new_node
        self.__count += 1
        return new_node

    def append(self, data: T) -> Node[T]:
        """Insert a value at the end of the list.

        Args:
            data: The value to insert.

        Returns:
            The newly created node.

        Complexity:
            O(1).
        """
        new_node = Node(data, prev_node=self.tail)
        if self.tail is None:
            self.head = new_node
        else:
            self.tail.next_node = new_node
        self.tail = new_node
        self.__count += 1
        return new_node

    def remove_node(self, node: Node[T]) -> T:
        """Unlink a node that is already known.

        This is the operation a singly linked list cannot do in constant time.
        Because the node knows both of its neighbours, they can be stitched
        together directly.

        Args:
            node: The node to unlink. Must belong to this list.

        Returns:
            The value the node held.

        Complexity:
            O(1).
        """
        if node.prev_node is None:
            self.head = node.next_node
        else:
            node.prev_node.next_node = node.next_node

        if node.next_node is None:
            self.tail = node.prev_node
        else:
            node.next_node.prev_node = node.prev_node

        # Detach so a stale reference cannot be used to walk the live list.
        node.prev_node = None
        node.next_node = None
        self.__count -= 1
        return node.data

    def remove(self, data: T) -> bool:
        """Remove the first node holding ``data``.

        Args:
            data: The value to remove.

        Returns:
            True if a node was removed, False if the value was not found.

        Complexity:
            O(n) to find the node, then O(1) to unlink it.
        """
        current = self.head
        while current is not None:
            if current.data == data:
                self.remove_node(current)
                return True
            current = current.next_node
        return False

    def pop_front(self) -> T:
        """Remove and return the value at the front.

        Raises:
            IndexError: If the list is empty.

        Complexity:
            O(1).
        """
        if self.head is None:
            raise IndexError("pop_front from an empty list")
        return self.remove_node(self.head)

    def pop_back(self) -> T:
        """Remove and return the value at the end.

        Raises:
            IndexError: If the list is empty.

        Complexity:
            O(1).
        """
        if self.tail is None:
            raise IndexError("pop_back from an empty list")
        return self.remove_node(self.tail)

    def find(self, data: T) -> Optional[Node[T]]:
        """Return the first node holding ``data``, or None if absent.

        Complexity:
            O(n).
        """
        current = self.head
        while current is not None:
            if current.data == data:
                return current
            current = current.next_node
        return None

    def clear(self) -> None:
        """Remove every node from the list."""
        self.head = None
        self.tail = None
        self.__count = 0

    def to_list(self) -> List[T]:
        """Return the values in order, head first."""
        return list(self)

    def to_list_reversed(self) -> List[T]:
        """Return the values in reverse order, tail first.

        Only possible because each node knows its predecessor.
        """
        values: List[T] = []
        current = self.tail
        while current is not None:
            values.append(current.data)
            current = current.prev_node
        return values

    def __len__(self) -> int:
        return self.__count

    def __iter__(self) -> Iterator[T]:
        """Walk the list from head to tail."""
        current = self.head
        while current is not None:
            yield current.data
            current = current.next_node

    def __reversed__(self) -> Iterator[T]:
        """Walk the list from tail to head, so ``reversed(dll)`` works."""
        current = self.tail
        while current is not None:
            yield current.data
            current = current.prev_node

    def __contains__(self, data: object) -> bool:
        return any(value == data for value in self)

    def __repr__(self) -> str:
        """Render the list as ``None <-> a <-> b <-> None``."""
        return " <-> ".join(["None"] + [repr(value) for value in self] + ["None"])
