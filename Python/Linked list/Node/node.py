class Node:
    """
    An object for storing a single node in a linked list.

    Attributes:
        data: The data stored in the node.
        next_node: A pointer to the next node in the linked list.
    """
    def __init__(self, data, next_node = None):
        self.data = data
        self.next_node = next_node
    
    # __repr__ method to return a string representation of the node
    # This is useful for debugging and logging purposes.
    # new_node = Node(5)
    # e.g print(repr(new_node)) will output: Node(data=5, next_node=None)
    def __repr__(self):
        return ((self.next_node == None) and f"Node(data={self.data})" or f"Node(data={self.data}, next_node={self.next_node})")

