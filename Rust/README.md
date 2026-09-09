# Data Structures & Algorithms in Rust

A progressively-built collection of data structures and algorithms written
in safe, idiomatic Rust (edition 2021), organized from beginner to advanced.
Each module includes unit tests.

## Project Structure

```
Rust/
├── Cargo.toml
└── src/
    ├── lib.rs                 # crate root exposing both modules
    ├── data_structures/
    │   ├── mod.rs
    │   ├── stack.rs           # Beginner - LIFO stack
    │   ├── queue.rs           # Beginner - FIFO queue
    │   ├── singly_linked_list.rs  # Beginner - singly linked list
    │   ├── hash_table.rs      # Intermediate - key-value store
    │   ├── binary_search_tree.rs  # Intermediate - sorted tree
    │   ├── trie.rs            # Advanced - prefix tree
    │   └── graph.rs           # Advanced - adjacency-list graph
    └── algorithms/
        ├── mod.rs
        ├── basics.rs              # Beginner - factorial, fib, prime, search
        ├── sorting.rs             # Intermediate - 5 sorts
        ├── searching.rs           # Intermediate - linear, binary
        ├── dynamic_programming.rs # Advanced - fib, knapsack, coin change, LCS, LIS
        └── graph_algorithms.rs    # Advanced - dijkstra, topo sort, cycles
```

## Beginner Level

### Data Structures
| Structure | File | Key Operations | Complexity |
|-----------|------|----------------|------------|
| Stack (LIFO) | `data_structures/stack.rs` | push, pop, peek | O(1) |
| Queue (FIFO) | `data_structures/queue.rs` | enqueue, dequeue, peek | O(1) |
| Singly Linked List | `data_structures/singly_linked_list.rs` | prepend, append, pop_front, find | O(1) ends, O(n) search |

### Algorithms (`algorithms/basics.rs`)
| Algorithm | Complexity |
|-----------|------------|
| Factorial | O(n) |
| Fibonacci | O(n) |
| Prime test (6k±1 optimization) | O(√n) |
| Power of two (bit trick) | O(1) |
| Binary search | O(log n) |

## Intermediate Level

### Data Structures
| Structure | File | Key Idea |
|-----------|------|----------|
| Hash Table | `data_structures/hash_table.rs` | separate chaining with DefaultHasher, auto-resize |
| Binary Search Tree | `data_structures/binary_search_tree.rs` | in/pre/post-order, height |

### Algorithms
| Algorithm | File | Time | Space |
|-----------|------|------|-------|
| Bubble Sort | `sorting.rs` | O(n²) | O(n) |
| Selection Sort | `sorting.rs` | O(n²) | O(n) |
| Insertion Sort | `sorting.rs` | O(n²) | O(n) |
| Merge Sort (stable) | `sorting.rs` | O(n log n) | O(n) |
| Quick Sort (Lomuto) | `sorting.rs` | O(n log n) avg | O(log n) |
| Linear Search | `searching.rs` | O(n) | O(1) |
| Binary Search | `searching.rs` | O(log n) | O(1) |
| First Occurrence | `searching.rs` | O(log n) | O(1) |

## Advanced Level

### Data Structures
| Structure | File | Use Case |
|-----------|------|----------|
| Trie | `data_structures/trie.rs` | autocomplete, prefix queries |
| Graph | `data_structures/graph.rs` | networks, BFS/DFS, cycles |

### Algorithms
| Algorithm | File | Time |
|-----------|------|------|
| Dijkstra | `graph_algorithms.rs` | O((V+E) log V) |
| Topological Sort | `graph_algorithms.rs` | O(V + E) |
| Directed Cycle Detection | `graph_algorithms.rs` | O(V + E) |
| Fibonacci | `dynamic_programming.rs` | O(n) |
| Climbing Stairs | `dynamic_programming.rs` | O(n) |
| Knapsack 0/1 | `dynamic_programming.rs` | O(n × capacity) |
| Coin Change | `dynamic_programming.rs` | O(amount × coins) |
| Longest Common Subsequence | `dynamic_programming.rs` | O(n × m) |
| Longest Increasing Subsequence | `dynamic_programming.rs` | O(n²) |

## How to Run

Prerequisites: **Rust 1.65+** (stable toolchain) and **Cargo**.

```bash
# Run all tests (each module has unit tests)
cargo test

# Also builds verified doctests in module doc-comments
cargo test --doc

# Check without linking (fast feedback)
cargo check
```

On Windows you may need the Microsoft C++ Build Tools for linking to
MSVC. The code itself type-checks with `cargo check` without them.

## Rust-specific notes

- **Ownership & borrowing**: every data structure is designed to be
  usable without `Rc`/`RefCell` for the samples. Values with `Clone`
  are supported broadly.
- **Generics**: all structures use `T` generic and constrain with
  what operations actually need (`Hash + Eq` for the hash table,
  `Ord + Clone` for the BST, `PartialEq` for list search).

## Author

Ariori Abdulrafiu
