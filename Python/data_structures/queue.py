"""Queue - a First-In-First-Out (FIFO) collection."""

from collections import deque
from typing import Deque, Generic, Iterator, List, Optional, TypeVar

T = TypeVar("T")


class Queue(Generic[T]):
    """A queue backed by ``collections.deque``.

    A plain list looks like it would work, but ``list.pop(0)`` is O(n): removing
    the front element shifts every other element down one slot. ``deque`` is a
    doubly linked list of blocks, so both ends are O(1). That single choice is
    the difference between an O(1) and an O(n) dequeue.

    Attributes:
        items: The underlying storage. Index 0 is the front of the queue.
    """

    def __init__(self, items: Optional[List[T]] = None) -> None:
        """Initialise the queue, optionally from an existing iterable.

        Args:
            items: Seed values, enqueued left to right.
        """
        self.items: Deque[T] = deque(items) if items else deque()

    def enqueue(self, item: T) -> None:
        """Add an item to the back of the queue.

        Args:
            item: The value to add.

        Complexity:
            O(1).
        """
        self.items.append(item)

    def dequeue(self) -> T:
        """Remove and return the item at the front of the queue.

        Returns:
            The value that was at the front.

        Raises:
            IndexError: If the queue is empty.

        Complexity:
            O(1).
        """
        if self.is_empty():
            raise IndexError("dequeue from an empty queue")
        return self.items.popleft()

    def peek(self) -> T:
        """Return the front item without removing it.

        Returns:
            The value at the front.

        Raises:
            IndexError: If the queue is empty.
        """
        if self.is_empty():
            raise IndexError("peek at an empty queue")
        return self.items[0]

    def is_empty(self) -> bool:
        """Check whether the queue has no items.

        Returns:
            True if the queue is empty, False otherwise.
        """
        return not self.items

    def clear(self) -> None:
        """Remove every item from the queue."""
        self.items.clear()

    def to_list(self) -> List[T]:
        """Return a copy of the contents, front first.

        Returns:
            A new list ordered front to back.
        """
        return list(self.items)

    def __len__(self) -> int:
        return len(self.items)

    def __iter__(self) -> Iterator[T]:
        """Iterate from the front of the queue to the back."""
        return iter(self.items)

    def __contains__(self, item: object) -> bool:
        return item in self.items

    def __repr__(self) -> str:
        return f"Queue({list(self.items)!r})"
