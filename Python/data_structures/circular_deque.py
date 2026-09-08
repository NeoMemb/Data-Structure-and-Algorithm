"""Circular deque - a fixed-capacity double-ended queue over a ring buffer."""

from typing import Generic, Iterator, List, Optional, TypeVar

T = TypeVar("T")


class CircularDeque(Generic[T]):
    """A double-ended queue stored in a fixed-size list used as a ring.

    The trick is that the "front" is just an index. Instead of shifting elements
    when the front is removed, the front index moves forward and wraps around
    with ``% capacity``. Nothing ever moves, so both ends are O(1) and the
    memory footprint never changes after construction.

    Because ``head == tail`` is ambiguous - it is true for both a full and an
    empty ring - the item count is tracked explicitly rather than inferred from
    the two indices.

    Attributes:
        capacity: The fixed maximum number of items.
    """

    def __init__(self, capacity: int) -> None:
        """Initialise an empty ring buffer.

        Args:
            capacity: Maximum number of items. Must be positive.

        Raises:
            ValueError: If capacity is not positive.
        """
        if capacity <= 0:
            raise ValueError("capacity must be a positive integer")
        self.capacity = capacity
        self._buffer: List[Optional[T]] = [None] * capacity
        self._head = 0  # index of the current front item
        self._count = 0

    def push_front(self, item: T) -> None:
        """Insert an item at the front.

        Args:
            item: The value to insert.

        Raises:
            IndexError: If the deque is full.

        Complexity:
            O(1).
        """
        if self.is_full():
            raise IndexError("push_front on a full deque")
        # Step the head backwards, wrapping past 0 round to the end.
        self._head = (self._head - 1) % self.capacity
        self._buffer[self._head] = item
        self._count += 1

    def push_back(self, item: T) -> None:
        """Insert an item at the back.

        Args:
            item: The value to insert.

        Raises:
            IndexError: If the deque is full.

        Complexity:
            O(1).
        """
        if self.is_full():
            raise IndexError("push_back on a full deque")
        self._buffer[(self._head + self._count) % self.capacity] = item
        self._count += 1

    def pop_front(self) -> T:
        """Remove and return the front item.

        Returns:
            The value that was at the front.

        Raises:
            IndexError: If the deque is empty.

        Complexity:
            O(1).
        """
        if self.is_empty():
            raise IndexError("pop_front from an empty deque")
        item = self._buffer[self._head]
        # Clear the slot so the buffer does not keep the value alive.
        self._buffer[self._head] = None
        self._head = (self._head + 1) % self.capacity
        self._count -= 1
        return item  # type: ignore[return-value]

    def pop_back(self) -> T:
        """Remove and return the back item.

        Returns:
            The value that was at the back.

        Raises:
            IndexError: If the deque is empty.

        Complexity:
            O(1).
        """
        if self.is_empty():
            raise IndexError("pop_back from an empty deque")
        index = (self._head + self._count - 1) % self.capacity
        item = self._buffer[index]
        self._buffer[index] = None
        self._count -= 1
        return item  # type: ignore[return-value]

    def front(self) -> T:
        """Return the front item without removing it.

        Raises:
            IndexError: If the deque is empty.
        """
        if self.is_empty():
            raise IndexError("front of an empty deque")
        return self._buffer[self._head]  # type: ignore[return-value]

    def back(self) -> T:
        """Return the back item without removing it.

        Raises:
            IndexError: If the deque is empty.
        """
        if self.is_empty():
            raise IndexError("back of an empty deque")
        return self._buffer[(self._head + self._count - 1) % self.capacity]  # type: ignore[return-value]

    def is_empty(self) -> bool:
        """Return True if the deque holds no items."""
        return self._count == 0

    def is_full(self) -> bool:
        """Return True if the deque has reached its capacity."""
        return self._count == self.capacity

    def to_list(self) -> List[T]:
        """Return the contents in logical order, front first.

        Returns:
            A new list ordered front to back.
        """
        return [
            self._buffer[(self._head + offset) % self.capacity]  # type: ignore[misc]
            for offset in range(self._count)
        ]

    def __len__(self) -> int:
        return self._count

    def __iter__(self) -> Iterator[T]:
        """Iterate from the front to the back."""
        return iter(self.to_list())

    def __repr__(self) -> str:
        return f"CircularDeque(capacity={self.capacity}, items={self.to_list()!r})"
