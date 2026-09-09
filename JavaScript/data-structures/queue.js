/**
 * Represents a Queue data structure.
 * @class
 * @classdesc A queue that operates on First In - First Out (FIFO) principle.
 * Elements are added to the rear and removed from the front.
 * @author Ariori Abdulrafiu
 * @version 1.0
 * @since 1.0.0
 *
 * @example
 * const queue = new Queue();
 * queue.enqueue(1);
 * queue.enqueue(2);
 * queue.dequeue(); // returns 1
 * queue.peek();    // returns 2
 */
class Queue {
    /**
     * Initialize a queue.
     * @constructor
     */
    constructor() {
        /** @type {Array<*>} */
        this.items = [];
        /** @type {number} */
        this.frontIndex = 0;
    }

    /**
     * Add an item to the rear of the queue.
     * @method
     * @param {*} item - The item to be added.
     * @complexity O(1) amortised
     */
    enqueue(item) {
        this.items.push(item);
    }

    /**
     * Remove and return the item at the front of the queue.
     * @method
     * @returns {*} The item removed from the front.
     * @throws {Error} If the queue is empty.
     * @complexity O(1)
     */
    dequeue() {
        if (this.isEmpty()) {
            throw new Error("dequeue from an empty queue");
        }
        const item = this.items[this.frontIndex];
        this.frontIndex++;
        // Compact the array when it gets large enough
        if (this.frontIndex > this.items.length / 2) {
            this.items = this.items.slice(this.frontIndex);
            this.frontIndex = 0;
        }
        return item;
    }

    /**
     * Return the item at the front without removing it.
     * @method
     * @returns {*} The item at the front.
     * @throws {Error} If the queue is empty.
     * @complexity O(1)
     */
    peek() {
        if (this.isEmpty()) {
            throw new Error("peek at an empty queue");
        }
        return this.items[this.frontIndex];
    }

    /**
     * Check whether the queue has no items.
     * @method
     * @returns {boolean} True if the queue is empty.
     */
    isEmpty() {
        return this.frontIndex >= this.items.length;
    }

    /**
     * Return the number of items in the queue.
     * @method
     * @returns {number} The number of items.
     */
    size() {
        return this.items.length - this.frontIndex;
    }

    /**
     * Remove all items from the queue.
     * @method
     */
    clear() {
        this.items = [];
        this.frontIndex = 0;
    }

    /**
     * Return the contents as an array, front first.
     * @method
     * @returns {Array<*>} Copy of the queue contents.
     */
    toArray() {
        return this.items.slice(this.frontIndex);
    }
}

export { Queue };
