"""Trie (Prefix Tree) - an efficient structure for string prefix queries.

Each node stores a dict of character -> child. Inserting "car", "cat",
and "cart" shares the "ca" prefix. Lookup time is O(word length)
regardless of how many words are stored.
"""

from typing import Dict, List, Optional


class TrieNode:
    """A single node in the trie.

    Attributes:
        children: Map of character to child node.
        is_end_of_word: True if this node marks the end of a word.
    """

    __slots__ = ("children", "is_end_of_word")

    def __init__(self) -> None:
        self.children: Dict[str, "TrieNode"] = {}
        self.is_end_of_word = False


class Trie:
    """A trie for storing and querying string prefixes.

    Supports insert, exact search, prefix search, autocomplete, and
    deletion. All word operations are O(word length).
    """

    def __init__(self) -> None:
        self.root = TrieNode()
        self._size = 0

    def insert(self, word: str) -> None:
        """Insert a word into the trie.

        Walks character by character, creating nodes for any letters
        that are missing. Marks the final node as the end of a word.

        Args:
            word: The word to insert.

        Complexity:
            O(word.length).
        """
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        if not node.is_end_of_word:
            node.is_end_of_word = True
            self._size += 1

    def _traverse(self, word: str) -> Optional[TrieNode]:
        """Return the node at the end of a prefix, or None."""
        node = self.root
        for ch in word:
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node

    def search(self, word: str) -> bool:
        """Check whether an exact word exists in the trie.

        Args:
            word: The word to look up.

        Returns:
            True if the word exists.

        Complexity:
            O(word.length).
        """
        node = self._traverse(word)
        return node is not None and node.is_end_of_word

    def starts_with(self, prefix: str) -> bool:
        """Check whether any word in the trie starts with the prefix.

        Args:
            prefix: The prefix to check.

        Returns:
            True if any word starts with prefix.

        Complexity:
            O(prefix.length).
        """
        return self._traverse(prefix) is not None

    def autocomplete(self, prefix: str) -> List[str]:
        """Return all words matching the given prefix.

        Walks to the prefix node, then does a DFS collecting every word
        in the subtree.

        Args:
            prefix: The prefix to match.

        Returns:
            All words that start with prefix.

        Complexity:
            O(k) walk + O(m) DFS where m is total chars in the subtree.
        """
        node = self._traverse(prefix)
        if node is None:
            return []
        results: List[str] = []
        self._collect(node, prefix, results)
        return results

    def _collect(self, node: TrieNode, prefix: str, results: List[str]) -> None:
        """DFS collecting all complete words in a subtree."""
        if node.is_end_of_word:
            results.append(prefix)
        for ch, child in node.children.items():
            self._collect(child, prefix + ch, results)
        if not node.children:
            return
        if node.is_end_of_word and not node.children:
            return

    def delete(self, word: str) -> bool:
        """Delete a word from the trie, cleaning up orphaned nodes.

        Args:
            word: The word to delete.

        Returns:
            True if the word was present and removed.

        Complexity:
            O(word.length).
        """
        return self._delete_helper(self.root, word, 0)

    def _delete_helper(self, node: TrieNode, word: str, index: int) -> bool:
        if index == len(word):
            if not node.is_end_of_word:
                return False
            node.is_end_of_word = False
            self._size -= 1
            return True

        ch = word[index]
        child = node.children.get(ch)
        if child is None:
            return False

        deleted = self._delete_helper(child, word, index + 1)

        if deleted and not child.children and not child.is_end_of_word:
            del node.children[ch]
        return deleted

    def keys(self) -> List[str]:
        """Return all words in the trie."""
        results: List[str] = []
        self._collect(self.root, "", results)
        return results

    def __len__(self) -> int:
        return self._size

    def __contains__(self, word: object) -> bool:
        return self.search(word)  # type: ignore[arg-type]

    def __repr__(self) -> str:
        return f"Trie({self.keys()!r})"
