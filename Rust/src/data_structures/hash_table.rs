/// Hash Table - key-value store with O(1) average lookup.
///
/// Uses separate chaining (each bucket is a Vec of key-value pairs) to
/// resolve collisions. When the load factor exceeds 0.75 the table is
/// resized to double its current capacity and every entry is rehashed.
///
/// # Examples
///
/// ```
/// use dsa::data_structures::hash_table::HashTable;
///
/// let mut ht = HashTable::new();
/// ht.set("name", 42);
/// assert_eq!(ht.get("name"), Some(&42));
/// ht.delete("name");
/// assert_eq!(ht.get("name"), None);
/// ```

use std::collections::hash_map::DefaultHasher;
use std::fmt::Debug;
use std::hash::{Hash, Hasher};

#[derive(Debug, Clone)]
pub struct HashTable<K, V> {
    buckets: Vec<Vec<(K, V)>>,
    capacity: usize,
    size: usize,
    load_factor: f64,
}

impl<K: Hash + Eq + Clone, V: Clone> HashTable<K, V> {
    /// Create a new hash table with the given initial capacity.
    pub fn new() -> Self {
        Self::with_capacity(16)
    }

    /// Create a hash table with a specific initial capacity.
    pub fn with_capacity(capacity: usize) -> Self {
        HashTable {
            buckets: (0..capacity).map(|_| Vec::new()).collect(),
            capacity,
            size: 0,
            load_factor: 0.75,
        }
    }

    fn hash(&self, key: &K) -> usize {
        let mut hasher = DefaultHasher::new();
        key.hash(&mut hasher);
        hasher.finish() as usize % self.capacity
    }

    /// Insert or update a key-value pair.
    ///
    /// O(1) amortised.
    pub fn set(&mut self, key: K, value: V) {
        let index = self.hash(&key);
        let bucket = &mut self.buckets[index];

        // Update existing key
        for (k, v) in bucket.iter_mut() {
            if *k == key {
                *v = value;
                return;
            }
        }

        // New key
        bucket.push((key, value));
        self.size += 1;

        if self.size as f64 / self.capacity as f64 > self.load_factor {
            self.resize();
        }
    }

    /// Retrieve the value for a given key.
    ///
    /// O(1) average.
    pub fn get(&self, key: &K) -> Option<&V> {
        let index = self.hash(key);
        for (k, v) in &self.buckets[index] {
            if k == key {
                return Some(v);
            }
        }
        None
    }

    /// Remove a key-value pair.
    ///
    /// Returns true if the key was present. O(1) average.
    pub fn delete(&mut self, key: &K) -> bool {
        let index = self.hash(key);
        let bucket = &mut self.buckets[index];
        let len_before = bucket.len();
        bucket.retain(|(k, _)| k != key);
        if bucket.len() < len_before {
            self.size -= 1;
            true
        } else {
            false
        }
    }

    /// Check whether a key exists.
    pub fn has(&self, key: &K) -> bool {
        self.get(key).is_some()
    }

    /// Return all keys.
    pub fn keys(&self) -> Vec<&K> {
        self.buckets.iter().flat_map(|b| b.iter().map(|(k, _)| k)).collect()
    }

    /// Return all values.
    pub fn values(&self) -> Vec<&V> {
        self.buckets.iter().flat_map(|b| b.iter().map(|(_, v)| v)).collect()
    }

    /// Return all key-value pairs.
    pub fn items(&self) -> Vec<(&K, &V)> {
        self.buckets.iter().flat_map(|b| b.iter().map(|(k, v)| (k, v))).collect()
    }

    /// Return the number of stored pairs.
    pub fn len(&self) -> usize {
        self.size
    }

    /// Return true if the table is empty.
    pub fn is_empty(&self) -> bool {
        self.size == 0
    }

    fn resize(&mut self) {
        let old: Vec<Vec<(K, V)>> = self.buckets.drain(..).collect();
        self.capacity *= 2;
        self.buckets = (0..self.capacity).map(|_| Vec::new()).collect();
        self.size = 0;
        for bucket in old {
            for (k, v) in bucket {
                self.set(k, v);
            }
        }
    }
}

impl<K: Hash + Eq + Clone, V: Clone> Default for HashTable<K, V> {
    fn default() -> Self {
        Self::new()
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn set_get_delete() {
        let mut ht = HashTable::new();
        ht.set("a", 1);
        ht.set("b", 2);
        assert_eq!(ht.get(&"a"), Some(&1));
        assert_eq!(ht.get(&"b"), Some(&2));
        assert!(ht.delete(&"a"));
        assert_eq!(ht.get(&"a"), None);
    }

    #[test]
    fn update() {
        let mut ht = HashTable::new();
        ht.set("x", 10);
        ht.set("x", 20);
        assert_eq!(ht.get(&"x"), Some(&20));
        assert_eq!(ht.len(), 1);
    }
}
