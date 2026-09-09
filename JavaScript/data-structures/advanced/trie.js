/**
 * Trie (Prefix Tree) - an efficient structure for string prefix queries.
 *
 * Each node stores a map of character -> child. Inserting "car", "cat",
 * and "cart" shares the "ca" prefix. Lookup time is O(word length)
 * regardless of how many words are stored.
 *
 * Used for: autocomplete, spell checking, IP routing, T9 predictive text.
 *
 * @class
 * @classdesc A trie for storing and querying string prefixes.
 * @author Ariori Abdulrafiu
 * @version 1.0
 * @since 3.0.0
 *
 * @example
 * const trie = new Trie();
 * trie.insert("hello");
 * trie.insert("help");
 * trie.search("hello");   // true
 * trie.startsWith("hel"); // true
 * trie.startsWith("xyz"); // false
 * trie.autocomplete("he"); // ["hello", "help"]
 */

class TrieNode {
    constructor() {
        /** @type {Map<string, TrieNode>} */
        this.children = new Map();
        /** @type {boolean} True if this node marks the end of a word. */
        this.isEndOfWord = false;
    }
}

class Trie {
    constructor() {
        /** @type {TrieNode} The root of the trie (empty string prefix). */
        this.root = new TrieNode();
        /** @type {number} Number of words inserted. */
        this.size = 0;
    }

    /**
     * Insert a word into the trie.
     *
     * Walks character by character, creating nodes for any letters that
     * are missing. Marks the final node as the end of a word.
     *
     * @method
     * @param {string} word
     * @complexity O(word.length)
     */
    insert(word) {
        let node = this.root;
        for (const ch of word) {
            if (!node.children.has(ch)) {
                node.children.set(ch, new TrieNode());
            }
            node = node.children.get(ch);
        }
        if (!node.isEndOfWord) {
            node.isEndOfWord = true;
            this.size++;
        }
    }

    /**
     * Return the node at the end of a prefix, or null if the prefix
     * is not present.
     *
     * @method
     * @param {string} word
     * @returns {TrieNode|null}
     * @complexity O(word.length)
     * @private
     */
    _traverse(word) {
        let node = this.root;
        for (const ch of word) {
            if (!node.children.has(ch)) return null;
            node = node.children.get(ch);
        }
        return node;
    }

    /**
     * Check whether an exact word exists in the trie.
     *
     * @method
     * @param {string} word
     * @returns {boolean}
     * @complexity O(word.length)
     */
    search(word) {
        const node = this._traverse(word);
        return node !== null && node.isEndOfWord;
    }

    /**
     * Check whether any word in the trie starts with the given prefix.
     *
     * @method
     * @param {string} prefix
     * @returns {boolean}
     * @complexity O(prefix.length)
     */
    startsWith(prefix) {
        return this._traverse(prefix) !== null;
    }

    /**
     * Return all words matching the given prefix (autocomplete).
     *
     * First walks to the prefix node, then does a DFS collecting every
     * word in the subtree.
     *
     * @method
     * @param {string} prefix
     * @returns {Array<string>} All words that start with prefix.
     * @complexity O(k) walk + O(m) DFS where m is total chars in subtree
     */
    autocomplete(prefix) {
        const node = this._traverse(prefix);
        if (!node) return [];

        const results = [];
        this._collect(node, prefix, results);
        return results;
    }

    /**
     * DFS collecting all complete words in a subtree.
     *
     * @method
     * @param {TrieNode} node
     * @param {string} prefix  The path so far.
     * @param {Array<string>} results
     * @private
     */
    _collect(node, prefix, results) {
        if (node.isEndOfWord) results.push(prefix);
        for (const [ch, child] of node.children) {
            this._collect(child, prefix + ch, results);
        }
    }

    /**
     * Delete a word from the trie, cleaning up orphaned nodes.
     *
     * @method
     * @param {string} word
     * @returns {boolean} True if the word was present and removed.
     * @complexity O(word.length)
     */
    delete(word) {
        return this._deleteHelper(this.root, word, 0);
    }

    /**
     * @private
     */
    _deleteHelper(node, word, index) {
        if (index === word.length) {
            if (!node.isEndOfWord) return false;
            node.isEndOfWord = false;
            this.size--;
            return true;
        }

        const ch = word[index];
        const child = node.children.get(ch);
        if (!child) return false;

        const deleted = this._deleteHelper(child, word, index + 1);

        // Remove the child if it's a leaf and no longer marks a word
        if (deleted && child.children.size === 0 && !child.isEndOfWord) {
            node.children.delete(ch);
        }
        return deleted;
    }

    /**
     * Return all words in the trie.
     *
     * @method
     * @returns {Array<string>}
     * @complexity O(total characters stored)
     */
    keys() {
        const results = [];
        this._collect(this.root, "", results);
        return results;
    }

    /**
     * Return the number of words stored.
     *
     * @method
     * @returns {number}
     */
    getSize() {
        return this.size;
    }
}

export { Trie };
