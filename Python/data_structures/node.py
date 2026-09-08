"""Node - the single building block shared by the linked list structures."""

from typing import Generic, Optional, TypeVar

T = TypeVar("T")


class Node(Generic[T]):
    """An object for storing a single node in a linked list.

    Attributes:
        data: The data stored in the node.
        next_node: A pointer to the next node in the linked list.
    """

    __slots__ = ("data", "next_node")

    def __init__(self, data: T, next_node: Optional["Node[T]"] = None) -> None:
        self.data = data
        self.next_node = next_node

    def __repr__(self) -> str:
        """Return a string representation of the node.

        Useful for debugging and logging purposes::

            new_node = Node(5)
            print(repr(new_node))       # Node(data=5)
        """
        if self.next_node is None:
            return f"Node(data={self.data})"
        return f"Node(data={self.data}, next_node={self.next_node})"
