/// Trie (Prefix Tree) - an efficient structure for string prefix queries.
///
/// Each node stores a map of char -> child. Inserting "car", "cat",
/// and "cart" shares the "ca" prefix. Lookup time is O(word length)
/// regardless of how many words are stored.
///
/// # Examples
///
/// ```
/// use dsa::data_structures::trie::Trie;
///
/// let mut trie = Trie::new();
/// trie.insert("hello");
/// trie.insert("help");
/// assert!(trie.search("hello"));
/// assert!(trie.starts_with("hel"));
/// assert_eq!(trie.autocomplete("he"), vec!["hello".to_string(), "help".to_string()]);
/// ```

use std::collections::HashMap;

#[derive(Debug, Clone, Default)]
struct TrieNode {
    children: HashMap<char, TrieNode>,
    is_end_of_word: bool,
}

impl TrieNode {
    fn new() -> Self {
        TrieNode {
            children: HashMap::new(),
            is_end_of_word: false,
        }
    }
}

#[derive(Debug, Clone, Default)]
pub struct Trie {
    root: TrieNode,
    size: usize,
}

impl Trie {
    /// Create an empty trie.
    pub fn new() -> Self {
        Trie {
            root: TrieNode::new(),
            size: 0,
        }
    }

    /// Insert a word into the trie.
    ///
    /// O(word.length).
    pub fn insert(&mut self, word: &str) {
        let mut node = &mut self.root;
        for ch in word.chars() {
            node = node.children.entry(ch).or_insert_with(TrieNode::new);
        }
        if !node.is_end_of_word {
            node.is_end_of_word = true;
            self.size += 1;
        }
    }

    /// Return the node at the end of a prefix, or None.
    fn traverse(&self, word: &str) -> Option<&TrieNode> {
        let mut node = &self.root;
        for ch in word.chars() {
            match node.children.get(&ch) {
                Some(next) => node = next,
                None => return None,
            }
        }
        Some(node)
    }

    /// Check whether an exact word exists in the trie.
    ///
    /// O(word.length).
    pub fn search(&self, word: &str) -> bool {
        self.traverse(word).map_or(false, |n| n.is_end_of_word)
    }

    /// Check whether any word starts with the given prefix.
    ///
    /// O(prefix.length).
    pub fn starts_with(&self, prefix: &str) -> bool {
        self.traverse(prefix).is_some()
    }

    /// Return all words matching the given prefix (autocomplete).
    pub fn autocomplete(&self, prefix: &str) -> Vec<String> {
        let mut results = Vec::new();
        if let Some(node) = self.traverse(prefix) {
            self.collect(node, prefix, &mut results);
        }
        results
    }

    fn collect(&self, node: &TrieNode, prefix: &str, results: &mut Vec<String>) {
        if node.is_end_of_word {
            results.push(prefix.to_string());
        }
        for (ch, child) in &node.children {
            let mut next = prefix.to_string();
            next.push(*ch);
            self.collect(child, &next, results);
        }
    }

    /// Return all words in the trie.
    pub fn keys(&self) -> Vec<String> {
        let mut results = Vec::new();
        self.collect(&self.root, "", &mut results);
        results
    }

    /// Return the number of words stored.
    pub fn len(&self) -> usize {
        self.size
    }

    /// Return true if the trie is empty.
    pub fn is_empty(&self) -> bool {
        self.size == 0
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn insert_and_search() {
        let mut trie = Trie::new();
        trie.insert("car");
        trie.insert("cat");
        trie.insert("cart");
        assert!(trie.search("car"));
        assert!(trie.search("cat"));
        assert!(trie.search("cart"));
        assert!(!trie.search("ca"));
        assert!(!trie.search("dog"));
    }

    #[test]
    fn starts_with() {
        let mut trie = Trie::new();
        trie.insert("hello");
        trie.insert("help");
        assert!(trie.starts_with("hel"));
        assert!(!trie.starts_with("xyz"));
    }

    #[test]
    fn autocomplete() {
        let mut trie = Trie::new();
        trie.insert("apple");
        trie.insert("app");
        trie.insert("apricot");
        let results = trie.autocomplete("ap");
        assert!(results.contains(&"apple".to_string()));
        assert!(results.contains(&"app".to_string()));
        assert!(results.contains(&"apricot".to_string()));
    }
}
