/**
 * Binary Search Tree - a sorted tree that supports O(log n) search.
 *
 * For every node, all values in its left subtree are strictly less and all
 * values in its right subtree are strictly greater. This ordering property
 * is what makes in-order traversal produce a sorted sequence.
 *
 * Worst case is O(n) when the tree degenerates into a linked list (e.g.
 * inserting already-sorted data). A self-balancing tree (AVL, Red-Black)
 * avoids this but is not implemented here for clarity.
 *
 * @class
 * @classdesc A binary search tree for comparable values.
 * @author Ariori Abdulrafiu
 * @version 1.0
 * @since 2.0.0
 *
 * @example
 * const bst = new BinarySearchTree();
 * bst.insert(8);
 * bst.insert(3);
 * bst.insert(10);
 * bst.search(3);  // { value: 3, left: null, right: null }
 * bst.inOrder();  // [3, 8, 10]
 */

class TreeNode {
    /**
     * @param {*} value
     */
    constructor(value) {
        /** @type {*} */
        this.value = value;
        /** @type {TreeNode|null} */
        this.left = null;
        /** @type {TreeNode|null} */
        this.right = null;
    }
}

class BinarySearchTree {
    constructor() {
        /** @type {TreeNode|null} */
        this.root = null;
        /** @type {number} */
        this.size = 0;
    }

    /**
     * Insert a value into the tree.
     *
     * Walks down from the root, comparing values, until an empty spot is
     * found. Duplicates are ignored.
     *
     * @method
     * @param {*} value
     * @complexity O(h) where h is the tree height
     */
    insert(value) {
        const node = new TreeNode(value);
        if (!this.root) {
            this.root = node;
            this.size++;
            return;
        }
        let current = this.root;
        while (true) {
            if (value === current.value) return; // ignore duplicates
            if (value < current.value) {
                if (!current.left) {
                    current.left = node;
                    this.size++;
                    return;
                }
                current = current.left;
            } else {
                if (!current.right) {
                    current.right = node;
                    this.size++;
                    return;
                }
                current = current.right;
            }
        }
    }

    /**
     * Search for a value in the tree.
     *
     * @method
     * @param {*} value
     * @returns {TreeNode|null} The node holding the value, or null.
     * @complexity O(h)
     */
    search(value) {
        let current = this.root;
        while (current) {
            if (value === current.value) return current;
            current = value < current.value ? current.left : current.right;
        }
        return null;
    }

    /**
     * Return the minimum value in the tree.
     *
     * @method
     * @returns {*} The minimum value.
     * @complexity O(h)
     */
    min() {
        if (!this.root) return null;
        let current = this.root;
        while (current.left) current = current.left;
        return current.value;
    }

    /**
     * Return the maximum value in the tree.
     *
     * @method
     * @returns {*} The maximum value.
     * @complexity O(h)
     */
    max() {
        if (!this.root) return null;
        let current = this.root;
        while (current.right) current = current.right;
        return current.value;
    }

    /**
     * Delete a value from the tree.
     *
     * Three cases:
     * 1. Node is a leaf -> just remove it.
     * 2. Node has one child -> replace it with that child.
     * 3. Node has two children -> replace with the in-order successor
     *    (smallest value in the right subtree), then delete the successor.
     *
     * @method
     * @param {*} value
     * @returns {boolean} True if the value was found and deleted.
     * @complexity O(h)
     */
    delete(value) {
        this.root = this._deleteNode(this.root, value);
        return this.size > 0;
    }

    /**
     * @private
     */
    _deleteNode(node, value) {
        if (!node) return null;

        if (value < node.value) {
            node.left = this._deleteNode(node.left, value);
        } else if (value > node.value) {
            node.right = this._deleteNode(node.right, value);
        } else {
            // Found the node to delete
            if (!node.left && !node.right) {
                this.size--;
                return null;
            }
            if (!node.left) {
                this.size--;
                return node.right;
            }
            if (!node.right) {
                this.size--;
                return node.left;
            }
            // Two children: replace with in-order successor
            let successor = node.right;
            while (successor.left) successor = successor.left;
            node.value = successor.value;
            node.right = this._deleteNode(node.right, successor.value);
        }
        return node;
    }

    /**
     * Return values in sorted order (in-order traversal).
     *
     * In-order: Left -> Root -> Right
     *
     * @method
     * @returns {Array<*>}
     * @complexity O(n)
     */
    inOrder() {
        const result = [];
        this._inOrder(this.root, result);
        return result;
    }

    /** @private */
    _inOrder(node, result) {
        if (!node) return;
        this._inOrder(node.left, result);
        result.push(node.value);
        this._inOrder(node.right, result);
    }

    /**
     * Return values in pre-order traversal.
     *
     * Pre-order: Root -> Left -> Right
     * Useful for creating a copy of the tree.
     *
     * @method
     * @returns {Array<*>}
     * @complexity O(n)
     */
    preOrder() {
        const result = [];
        this._preOrder(this.root, result);
        return result;
    }

    /** @private */
    _preOrder(node, result) {
        if (!node) return;
        result.push(node.value);
        this._preOrder(node.left, result);
        this._preOrder(node.right, result);
    }

    /**
     * Return values in post-order traversal.
     *
     * Post-order: Left -> Right -> Root
     * Useful for deleting a tree.
     *
     * @method
     * @returns {Array<*>}
     * @complexity O(n)
     */
    postOrder() {
        const result = [];
        this._postOrder(this.root, result);
        return result;
    }

    /** @private */
    _postOrder(node, result) {
        if (!node) return;
        this._postOrder(node.left, result);
        this._postOrder(node.right, result);
        result.push(node.value);
    }

    /**
     * Compute the height of the tree.
     *
     * @method
     * @returns {number} Height (-1 for an empty tree).
     * @complexity O(n)
     */
    height() {
        return this._height(this.root);
    }

    /** @private */
    _height(node) {
        if (!node) return -1;
        return 1 + Math.max(this._height(node.left), this._height(node.right));
    }

    /**
     * Compute the height of the tree iteratively using BFS (level-order).
     *
     * @method
     * @returns {number}
     * @complexity O(n)
     */
    heightBFS() {
        if (!this.root) return -1;
        let height = -1;
        let queue = [this.root];
        while (queue.length > 0) {
            height++;
            const nextQueue = [];
            for (const node of queue) {
                if (node.left) nextQueue.push(node.left);
                if (node.right) nextQueue.push(node.right);
            }
            queue = nextQueue;
        }
        return height;
    }
}

export { BinarySearchTree, TreeNode };
