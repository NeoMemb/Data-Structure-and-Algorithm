"""Stack - a Last-In-First-Out (LIFO) collection.

Also written as FILO (First-In-Last-Out); both names describe the same rule:
the last item you push is the first one you pop.
"""

from typing import Generic, Iterator, List, Optional, TypeVar

T = TypeVar("T")


class Stack(Generic[T]):
    """A stack backed by a Python list.

    Appending to and popping from the *end* of a list are both amortised O(1),
    which is why the top of the stack is the end of the list rather than the
    front. Using index 0 as the top would make every push and pop O(n), because
    the list would have to shift every remaining element.

    Attributes:
        items: The underlying storage. The last element is the top of the stack.
    """

    def __init__(self, items: Optional[List[T]] = None) -> None:
        """Initialise the stack, optionally from an existing iterable.

        Args:
            items: Seed values, pushed left to right. The last one ends up on top.
        """
        self.items: List[T] = list(items) if items else []

    def push(self, item: T) -> None:
        """Add an item to the top of the stack.

        Args:
            item: The value to add.

        Complexity:
            O(1) amortised.
        """
        self.items.append(item)

    def pop(self) -> T:
        """Remove and return the item on top of the stack.

        Returns:
            The value that was on top.

        Raises:
            IndexError: If the stack is empty.

        Complexity:
            O(1).
        """
        if self.is_empty():
            raise IndexError("pop from an empty stack")
        return self.items.pop()

    def peek(self) -> T:
        """Return the item on top without removing it.

        Returns:
            The value on top.

        Raises:
            IndexError: If the stack is empty.

        Complexity:
            O(1).
        """
        if self.is_empty():
            raise IndexError("peek at an empty stack")
        return self.items[-1]

    def is_empty(self) -> bool:
        """Check whether the stack has no items.

        Returns:
            True if the stack is empty, False otherwise.
        """
        return not self.items

    def clear(self) -> None:
        """Remove every item from the stack."""
        self.items.clear()

    def to_list(self) -> List[T]:
        """Return a copy of the contents, bottom first.

        A copy is returned rather than ``self.items`` itself so callers cannot
        mutate the stack's storage behind its back.

        Returns:
            A new list ordered bottom to top.
        """
        return list(self.items)

    def __len__(self) -> int:
        """Return the number of items, so ``len(stack)`` works.

        Keeping the count in the list itself (rather than a separate counter)
        means there is no second source of truth to fall out of sync.
        """
        return len(self.items)

    def __iter__(self) -> Iterator[T]:
        """Iterate from the top of the stack down to the bottom.

        Top-down is the order that matches how a stack is consumed by popping.
        """
        return iter(reversed(self.items))

    def __contains__(self, item: object) -> bool:
        """Support ``item in stack``."""
        return item in self.items

    def __repr__(self) -> str:
        return f"Stack({self.items!r})"
