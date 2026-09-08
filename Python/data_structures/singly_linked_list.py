"""Singly linked list - values in nodes, each pointing to the next."""

from typing import Generic, Iterator, List, Optional, TypeVar

from .node import Node

T = TypeVar("T")


class SinglyLinkedList(Generic[T]):
    """Linear data structure that stores values in nodes.

    The list maintains a reference to the first node, also called head. Each
    node points to the next node in the list.

    A ``tail`` reference is kept alongside ``head`` purely so that ``append``
    is O(1); without it, every append would have to walk the whole list to
    find the end.

    Attributes:
        head: The head node of the list.
        tail: The last node of the list.
    """

    def __init__(self, items: Optional[List[T]] = None) -> None:
        """Initialise the list, optionally from an existing iterable.

        Args:
            items: Seed values, appended left to right.
        """
        self.head: Optional[Node[T]] = None
        self.tail: Optional[Node[T]] = None
        # Maintaining a count attribute allows for len() to be implemented in
        # constant time
        self.__count = 0
        for item in items or []:
            self.append(item)

    def is_empty(self) -> bool:
        """Check if the linked list is empty.

        Returns:
            True if the linked list is empty, False otherwise.
        """
        return self.head is None

    def prepend(self, data: T) -> None:
        """Insert a value at the front of the list.

        Args:
            data: The value to insert.

        Complexity:
            O(1).
        """
        new_node = Node(data, next_node=self.head)
        self.head = new_node
        if self.tail is None:
            # First node in an empty list is both the head and the tail.
            self.tail = new_node
        self.__count += 1

    def append(self, data: T) -> None:
        """Insert a value at the end of the list.

        Args:
            data: The value to insert.

        Complexity:
            O(1), thanks to the tail reference.
        """
        new_node = Node(data)
        if self.tail is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next_node = new_node
            self.tail = new_node
        self.__count += 1

    def insert_at(self, index: int, data: T) -> None:
        """Insert a value so that it ends up at ``index``.

        Args:
            index: Position to insert at, from 0 to len(self) inclusive.
            data: The value to insert.

        Raises:
            IndexError: If index is outside 0..len(self).

        Complexity:
            O(n).
        """
        if index < 0 or index > self.__count:
            raise IndexError(f"index {index} out of range for insert")
        if index == 0:
            self.prepend(data)
            return
        if index == self.__count:
            self.append(data)
            return

        # Stop at the node *before* the target position so its pointer can be
        # rewired. index > 0 is guaranteed here, so previous is never None.
        previous = self.head
        for _ in range(index - 1):
            assert previous is not None
            previous = previous.next_node
        assert previous is not None
        previous.next_node = Node(data, next_node=previous.next_node)
        self.__count += 1

    def find(self, data: T) -> Optional[Node[T]]:
        """Return the first node holding ``data``, or None if absent.

        Args:
            data: The value to look for.

        Returns:
            The matching node, or None.

        Complexity:
            O(n).
        """
        current = self.head
        while current is not None:
            if current.data == data:
                return current
            current = current.next_node
        return None

    def index_of(self, data: T) -> int:
        """Return the position of the first node holding ``data``.

        Args:
            data: The value to look for.

        Returns:
            The zero-based index, or -1 if the value is absent.

        Complexity:
            O(n).
        """
        current = self.head
        position = 0
        while current is not None:
            if current.data == data:
                return position
            current = current.next_node
            position += 1
        return -1

    def remove(self, data: T) -> bool:
        """Remove the first node holding ``data``.

        Args:
            data: The value to remove.

        Returns:
            True if a node was removed, False if the value was not found.

        Complexity:
            O(n).
        """
        previous: Optional[Node[T]] = None
        current = self.head
        while current is not None:
            if current.data == data:
                if previous is None:
                    self.head = current.next_node
                else:
                    previous.next_node = current.next_node
                # Removing the last node leaves the tail dangling at a node
                # that is no longer in the list, so move it back.
                if current is self.tail:
                    self.tail = previous
                self.__count -= 1
                return True
            previous = current
            current = current.next_node
        return False

    def pop_front(self) -> T:
        """Remove and return the value at the front of the list.

        Returns:
            The value that was at the front.

        Raises:
            IndexError: If the list is empty.

        Complexity:
            O(1).
        """
        if self.head is None:
            raise IndexError("pop_front from an empty list")
        data = self.head.data
        self.head = self.head.next_node
        if self.head is None:
            self.tail = None
        self.__count -= 1
        return data

    def reverse(self) -> None:
        """Reverse the list in place.

        Walks the list once, flipping each ``next_node`` to point at the node
        just visited. Three references are enough - no extra storage - which is
        what makes this O(n) time and O(1) space.

        Complexity:
            O(n) time, O(1) space.
        """
        previous: Optional[Node[T]] = None
        current = self.head
        self.tail = self.head
        while current is not None:
            following = current.next_node
            current.next_node = previous
            previous = current
            current = following
        self.head = previous

    def clear(self) -> None:
        """Remove every node from the list."""
        self.head = None
        self.tail = None
        self.__count = 0

    def to_list(self) -> List[T]:
        """Return the values in order, head first.

        Returns:
            A new list of the stored values.
        """
        return list(self)

    def __len__(self) -> int:
        """Get the number of nodes in the linked list.

        Returns:
            The number of nodes in the linked list.
        """
        return self.__count

    def __iter__(self) -> Iterator[T]:
        """Walk the list from head to tail, yielding each value."""
        current = self.head
        while current is not None:
            yield current.data
            current = current.next_node

    def __contains__(self, data: object) -> bool:
        return any(value == data for value in self)

    def __repr__(self) -> str:
        """Render the list as ``a -> b -> c -> None``."""
        return " -> ".join([repr(value) for value in self] + ["None"])


# The class was originally called Linked_list; keep the old name working.
Linked_list = SinglyLinkedList
