"""Hash Table - key-value store with O(1) average lookup.

Uses separate chaining (each bucket is a list) to resolve collisions.
When the load factor exceeds 0.75 the table is resized and every entry
is rehashed.
"""

from typing import Any, Generic, Iterator, List, Optional, Tuple, TypeVar

K = TypeVar("K")
V = TypeVar("V")


class HashTable(Generic[K, V]):
    """A generic hash table mapping keys to values.

    Attributes:
        capacity: Number of buckets.
        size: Number of stored key-value pairs.
        load_factor: Maximum ratio of size to capacity before resizing.
    """

    def __init__(self, capacity: int = 16, load_factor: float = 0.75) -> None:
        """Initialise the hash table.

        Args:
            capacity: Initial number of buckets (must be positive).
            load_factor: Threshold that triggers a resize.
        """
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self.capacity = capacity
        self.load_factor = load_factor
        self.size = 0
        self._buckets: List[List[Tuple[K, V]]] = [[] for _ in range(capacity)]

    def _hash(self, key: K) -> int:
        """Compute a bucket index for the given key.

        Uses a polynomial rolling hash on the string representation.

        Args:
            key: The key to hash.

        Returns:
            An index in [0, capacity).
        """
        h = 0
        prime = 31
        for ch in str(key):
            h = (h * prime + ord(ch)) % self.capacity
        return h

    def set(self, key: K, value: V) -> None:
        """Insert or update a key-value pair.

        Args:
            key: The key.
            value: The value to associate with the key.

        Complexity:
            O(1) amortised.
        """
        index = self._hash(key)
        bucket = self._buckets[index]

        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return

        bucket.append((key, value))
        self.size += 1

        if self.size / self.capacity > self.load_factor:
            self._resize()

    def get(self, key: K) -> Optional[V]:
        """Retrieve the value for a given key.

        Args:
            key: The key to look up.

        Returns:
            The value, or None if the key is absent.

        Complexity:
            O(1) average.
        """
        index = self._hash(key)
        for k, v in self._buckets[index]:
            if k == key:
                return v
        return None

    def delete(self, key: K) -> bool:
        """Remove a key-value pair.

        Args:
            key: The key to remove.

        Returns:
            True if the key was present and removed.

        Complexity:
            O(1) average.
        """
        index = self._hash(key)
        bucket = self._buckets[index]
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket.pop(i)
                self.size -= 1
                return True
        return False

    def has(self, key: K) -> bool:
        """Check whether a key exists."""
        return self.get(key) is not None

    def keys(self) -> List[K]:
        """Return all keys."""
        return [k for bucket in self._buckets for k, _ in bucket]

    def values(self) -> List[V]:
        """Return all values."""
        return [v for bucket in self._buckets for _, v in bucket]

    def items(self) -> List[Tuple[K, V]]:
        """Return all key-value pairs."""
        return [item for bucket in self._buckets for item in bucket]

    def _resize(self) -> None:
        """Double capacity and rehash every entry."""
        old = self._buckets
        self.capacity *= 2
        self._buckets = [[] for _ in range(self.capacity)]
        self.size = 0
        for bucket in old:
            for k, v in bucket:
                self.set(k, v)

    def __len__(self) -> int:
        return self.size

    def __contains__(self, key: object) -> bool:
        return self.has(key)  # type: ignore[arg-type]

    def __iter__(self) -> Iterator[K]:
        return iter(self.keys())

    def __repr__(self) -> str:
        pairs = ", ".join(f"{k!r}: {v!r}" for k, v in self.items())
        return f"{{{pairs}}}"
