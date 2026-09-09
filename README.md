# Data Structures & Algorithms

A comprehensive, progressively-structured collection of data structures
and algorithms implemented in **three languages**: JavaScript, Python,
and Rust.

Each language folder contains the **same curriculum** so you can compare
how each language expresses the same algorithm, and learn idiomatic
differences (ownership in Rust, type hints in Python, ES modules in JS).

```
Data-Structure-and-Algorithm/
├── JavaScript/     # ES modules, Node 18+
├── Python/         # 3.10+, type hints
├── Rust/           # edition 2021, cargo
├── LICENSE
└── README.md
```

## Curriculum

### 📗 Beginner Level
The fundamentals: simple linear structures and basic math algorithms.

**Data Structures**
| Topic | JavaScript | Python | Rust |
|-------|-----------|--------|------|
| Stack (LIFO) | ✅ | ✅ | ✅ |
| Queue (FIFO) | ✅ | ✅ | ✅ |
| Singly Linked List | ✅ | ✅ | ✅ |
| Doubly Linked List | — | ✅ | — |
| Circular Deque | — | ✅ | — |

**Algorithms**
- Factorial (iterative + recursive)
- Fibonacci
- Prime detection (6k±1 optimization)
- Power-of-two detection (bit trick)
- Linear & binary search

### 📘 Intermediate Level
The workhorse structures: hash tables, binary search trees, and the
classic sorting algorithms.

**Data Structures**
| Topic | JavaScript | Python | Rust |
|-------|-----------|--------|------|
| Hash Table (separate chaining, auto-resize) | ✅ | ✅ | ✅ |
| Binary Search Tree (in/pre/post-order, height) | ✅ | ✅ | ✅ |

**Algorithms**
- Bubble, Selection, Insertion, Merge, Quick sort
- Linear & binary search & first-occurrence

**Complexity reference:**
| Sort | Best | Average | Worst | Space | Stable |
|------|------|---------|-------|-------|--------|
| Bubble | O(n) | O(n²) | O(n²) | O(1)* | ✅ |
| Selection | O(n²) | O(n²) | O(n²) | O(1)* | ❌ |
| Insertion | O(n) | O(n²) | O(n²) | O(1)* | ✅ |
| Merge | O(n log n) | O(n log n) | O(n log n) | O(n) | ✅ |
| Quick | O(n log n) | O(n log n) | O(n²) | O(log n) | ❌ |
*in-place variants; these copies return new arrays/lists.

### 📕 Advanced Level
The challenging material: tries, graphs, dynamic programming, and
graph algorithms.

**Data Structures**
| Topic | JavaScript | Python | Rust |
|-------|-----------|--------|------|
| Trie (autocomplete) | ✅ | ✅ | ✅ |
| Graph (BFS/DFS, cycles, shortest path) | ✅ | ✅ | ✅ |

**Algorithms**
| Topic | JavaScript | Python | Rust |
|-------|-----------|--------|------|
| Dijkstra (shortest path) | ✅ | ✅ | ✅ |
| Kruskal (MST) | ✅ | ✅ | — |
| Topological Sort | ✅ | ✅ | ✅ |
| Fibonacci (tabulation + memoization) | ✅ | ✅ | ✅ |
| Climbing Stairs | ✅ | ✅ | ✅ |
| Knapsack 0/1 | ✅ | ✅ | ✅ |
| Coin Change | ✅ | ✅ | ✅ |
| LCS (Longest Common Subsequence) | ✅ | ✅ | ✅ |
| LIS (Longest Increasing Subsequence) | ✅ | ✅ | ✅ |
| Cycle detection (directed/undirected) | ✅ | ✅ | ✅ |

## How to Use

Each language folder has its own `README.md` with the full mapping of
topics to files plus run instructions:

| Language | README | Run tests |
|----------|--------|-----------|
| JavaScript | [`JavaScript/README.md`](JavaScript/README.md) | `npm test` |
| Python | [`Python/README.md`](Python/README.md) | `python -m pytest` (or import) |
| Rust | [`Rust/README.md`](Rust/README.md) | `cargo test` |

## Quick Start

**JavaScript**
```bash
cd JavaScript
node data-structures/queue.js        # run any example
npm test                             # run the test suite
```

**Python**
```bash
cd Python
python -c "from data_structures.stack import Stack; s = Stack(); s.push(1); print(s.pop())"
```

**Rust**
```bash
cd Rust
cargo test       # runs all unit tests + doctests
cargo check      # fast type-check without linking
```

## Design Principles

1. **Same curriculum, three idioms.** Every topic exists in all three
   languages so you can compare implementations side by side.
2. **Documented complexity.** Every operation and algorithm is annotated
   with its Big-O time/space.
3. **Readable, teachable code.** Each file has structured JSDoc/docstring/
   rustdoc comments explaining *why* an approach works, not just *what*.
4. **Safe Rust.** No `unsafe` where avoidable; using ownership to model
   the data, with unit tests in every file.

## License

MIT — see [`LICENSE`](LICENSE).

## Author

Ariori Abdulrafiu
