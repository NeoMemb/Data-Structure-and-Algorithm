class Singly_ll:
    """
    Linear data structure that stores values in nodes. The list maintains a reference to the first node, also called head. Each node points to the next node in the list

    Attributes:
        head: The head node of the list
    """

    def __init__(self):
        self.head = None
        # Maintaining a count attribute allows for len() to be implemented in
        # constant time
        self.__count = 0

    def is_empty(self):
        """
        Check if the linked list is empty.

        Returns:
            True if the linked list is empty, False otherwise.
        """
        return self.head is None

    def __len__(self):
        """
        Get the number of nodes in the linked list.

        Returns:
            The number of nodes in the linked list.
        """
        return self.__count
