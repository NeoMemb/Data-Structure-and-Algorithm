/**
 * Hash Table - key-value store with O(1) average lookup.
 *
 * Uses separate chaining (each bucket is a linked list) to resolve
 * collisions. When the load factor exceeds 0.75 the table is resized
 * to double its current capacity and every entry is rehashed.
 *
 * @class
 * @classdesc A generic hash table mapping keys to values.
 * @author Ariori Abdulrafiu
 * @version 1.0
 * @since 2.0.0
 *
 * @example
 * const ht = new HashTable();
 * ht.set("name", "Alice");
 * ht.get("name"); // "Alice"
 * ht.delete("name");
 */
class HashTable {
    /**
     * @param {number} capacity - Initial number of buckets (default 16).
     */
    constructor(capacity = 16) {
        /** @type {Array<Array<[*, *]>>} */
        this.buckets = Array.from({ length: capacity }, () => []);
        /** @type {number} */
        this.capacity = capacity;
        /** @type {number} */
        this.size = 0;
        /** @type {number} */
        this.loadFactor = 0.75;
    }

    /**
     * Hash a string key into a bucket index.
     *
     * Uses a simple polynomial rolling hash:
     *   hash = (s[0]*p^0 + s[1]*p^1 + ...) mod capacity
     *
     * @method
     * @param {string} key
     * @returns {number} Bucket index in [0, capacity).
     * @complexity O(key.length)
     * @private
     */
    _hash(key) {
        let hash = 0;
        const prime = 31;
        for (let i = 0; i < key.length; i++) {
            hash = (hash * prime + key.charCodeAt(i)) % this.capacity;
        }
        return hash;
    }

    /**
     * Insert or update a key-value pair.
     *
     * If the key already exists its value is overwritten.
     * The table is rehashed when the load factor is exceeded.
     *
     * @method
     * @param {*} key
     * @param {*} value
     * @complexity O(1) amortised
     */
    set(key, value) {
        const index = this._hash(String(key));
        const bucket = this.buckets[index];

        // Check if the key already exists and update it
        for (let i = 0; i < bucket.length; i++) {
            if (bucket[i][0] === key) {
                bucket[i][1] = value;
                return;
            }
        }

        // New key - append to the bucket
        bucket.push([key, value]);
        this.size++;

        // Resize if load factor exceeded
        if (this.size / this.capacity > this.loadFactor) {
            this._resize();
        }
    }

    /**
     * Retrieve the value for a given key.
     *
     * @method
     * @param {*} key
     * @returns {*} The value, or undefined if the key is absent.
     * @complexity O(1) average
     */
    get(key) {
        const index = this._hash(String(key));
        const bucket = this.buckets[index];
        for (const [k, v] of bucket) {
            if (k === key) return v;
        }
        return undefined;
    }

    /**
     * Remove a key-value pair.
     *
     * @method
     * @param {*} key
     * @returns {boolean} True if the key was present and removed.
     * @complexity O(1) average
     */
    delete(key) {
        const index = this._hash(String(key));
        const bucket = this.buckets[index];
        for (let i = 0; i < bucket.length; i++) {
            if (bucket[i][0] === key) {
                bucket.splice(i, 1);
                this.size--;
                return true;
            }
        }
        return false;
    }

    /**
     * Check whether a key exists.
     *
     * @method
     * @param {*} key
     * @returns {boolean}
     * @complexity O(1) average
     */
    has(key) {
        return this.get(key) !== undefined;
    }

    /**
     * Return all keys.
     *
     * @method
     * @returns {Array<*>}
     * @complexity O(capacity + size)
     */
    keys() {
        const result = [];
        for (const bucket of this.buckets) {
            for (const [k] of bucket) {
                result.push(k);
            }
        }
        return result;
    }

    /**
     * Return all values.
     *
     * @method
     * @returns {Array<*>}
     * @complexity O(capacity + size)
     */
    values() {
        const result = [];
        for (const bucket of this.buckets) {
            for (const [, v] of bucket) {
                result.push(v);
            }
        }
        return result;
    }

    /**
     * Return all key-value pairs.
     *
     * @method
     * @returns {Array<[*, *]>}
     */
    entries() {
        const result = [];
        for (const bucket of this.buckets) {
            for (const entry of bucket) {
                result.push(entry);
            }
        }
        return result;
    }

    /**
     * Double the capacity and rehash every entry.
     *
     * @method
     * @returns {void}
     * @complexity O(capacity + size)
     * @private
     */
    _resize() {
        const oldBuckets = this.buckets;
        this.capacity *= 2;
        this.buckets = Array.from({ length: this.capacity }, () => []);
        this.size = 0;

        for (const bucket of oldBuckets) {
            for (const [key, value] of bucket) {
                this.set(key, value);
            }
        }
    }
}

export { HashTable };
