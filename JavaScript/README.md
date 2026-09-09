# Data Structures & Algorithms in JavaScript

A progressively-built collection of data structures and algorithms written
in modern JavaScript (ES modules), organized from beginner to advanced.

## Project Structure

```
JavaScript/
├── data-structures/
│   ├── stack.js              # Beginner - LIFO stack
│   ├── linkedList.js         # Beginner - singly linked list
│   ├── queue.js              # Beginner - FIFO queue
│   ├── intermediate/
│   │   ├── hashTable.js      # Intermediate - key-value store (separate chaining)
│   │   └── binarySearchTree.js  # Intermediate - sorted tree
│   └── advanced/
│       ├── trie.js           # Advanced - prefix tree
│       └── graph.js          # Advanced - adjacency-list graph
├── algorithms/
│   ├── recursive_factorial.js  # Beginner - recursion
│   ├── isPrime.js              # Beginner - primality test
│   ├── isPowerOfTwo.js         # Beginner - bit manipulation
│   ├── intermediate/
│   │   ├── sorting.js          # Intermediate - bubble, selection, insertion, merge, quick
│   │   └── searching.js        # Intermediate - linear, binary, first occurrence
│   └── advanced/
│       ├── dynamicProgramming.js  # Advanced - fib, knapsack, coin change, LCS, LIS
│       └── graphAlgorithms.js     # Advanced - dijkstra, kruskal, topological sort
└── package.json
```

## Beginner Level

### Data Structures
| Structure | File | Key Operations | Complexity |
|-----------|------|----------------|------------|
| Stack (LIFO) | `data-structures/stack.js` | append, pop, peek, size | O(1) |
| Singly Linked List | `data-structures/linkedList.js` | prepend, append, deleteAfter | O(1) prepend/append, O(n) search |
| Queue (FIFO) | `data-structures/queue.js` | enqueue, dequeue, peek | O(1) |

### Algorithms
| Algorithm | File | Complexity |
|-----------|------|------------|
| Factorial (recursive) | `algorithms/recursive_factorial.js` | O(n) time, O(n) space |
| Prime test | `algorithms/isPrime.js` | O(n) |
| Power of two | `algorithms/isPowerOfTwo.js` | O(1) via bit trick |

## Intermediate Level

### Data Structures
| Structure | File | Key Idea |
|-----------|------|----------|
| Hash Table | `data-structures/intermediate/hashTable.js` | O(1) average lookup with separate chaining + automatic resizing at 0.75 load factor |
| Binary Search Tree | `data-structures/intermediate/binarySearchTree.js` | O(log n) search on balanced trees; 3 delete cases |

### Algorithms
| Algorithm | File | Time | Space | Notes |
|-----------|------|------|-------|-------|
| Bubble Sort | `sorting.js` | O(n²) | O(n) | early exit on sorted |
| Selection Sort | `sorting.js` | O(n²) | O(n) | minimum-to-front |
| Insertion Sort | `sorting.js` | O(n²) | O(n) | good on nearly-sorted |
| Merge Sort | `sorting.js` | O(n log n) | O(n) | **stable** |
| Quick Sort | `sorting.js` | O(n log n) avg | O(log n) stack | not stable, Lomuto partition |
| Linear Search | `searching.js` | O(n) | O(1) | any array |
| Binary Search | `searching.js` | O(log n) | O(1) | sorted array |

## Advanced Level

### Data Structures
| Structure | File | Use Case |
|-----------|------|----------|
| Trie | `data-structures/advanced/trie.js` | autocomplete, spell-check, prefix queries |
| Graph | `data-structures/advanced/graph.js` | networks, BFS/DFS, cycle detection, shortest paths |

### Algorithms
| Algorithm | File | Time | Notes |
|-----------|------|------|-------|
| Dijkstra | `graphAlgorithms.js` | O((V+E) log V) | shortest path, non-negative weights |
| Kruskal MST | `graphAlgorithms.js` | O(E log E) | union-find with path compression |
| Topological Sort | `graphAlgorithms.js` | O(V + E) | Kahn's algorithm, DAGs only |
| Fibonacci (tabulation) | `dynamicProgramming.js` | O(n) | bottom-up |
| Fibonacci (memoization) | `dynamicProgramming.js` | O(n) | top-down |
| Climbing Stairs | `dynamicProgramming.js` | O(n) | Fibonacci in disguise |
| Knapsack 0/1 | `dynamicProgramming.js` | O(n × capacity) | with item reconstruction |
| Coin Change | `dynamicProgramming.js` | O(amount × coins) | minimum coins |
| Longest Common Subsequence | `dynamicProgramming.js` | O(n × m) | LCS length |
| Longest Increasing Subsequence | `dynamicProgramming.js` | O(n²) | with reconstruction |

## How to Run

Prerequisites: **Node.js 18+** (ES modules require modern Node).

```bash
# Run a single module with a demo
node data-structures/queue.js

# Run tests (when present)
npm test

# Run a demo entry point
npm run demo
```

## Complexity Cheat Sheet

Notation: **n** = number of elements.

| Data Structure | Access | Search | Insert | Delete | Notes |
|----------------|--------|--------|--------|--------|-------|
| Stack | O(n) | O(n) | O(1)* | O(1)* | *top only |
| Queue | O(n) | O(n) | O(1)* | O(1)* | *back/front |
| Linked List | O(n) | O(n) | O(1)* | O(1)* | *known position |
| Hash Table | O(1) | O(1) | O(1) | O(1) | average |
| BST | O(log n) | O(log n) | O(log n) | O(log n) | balanced |

## Author

Ariori Abdulrafiu
