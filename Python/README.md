# Data Structures & Algorithms in Python

A progressively-built collection of data structures and algorithms written
in modern Python (3.10+ with type hints), organized from beginner to advanced.

## Project Structure

```
Python/
├── data_structures/
│   ├── node.py                    # Beginner - building block for linked lists
│   ├── stack.py                   # Beginner - LIFO stack
│   ├── queue.py                   # Beginner - FIFO queue
│   ├── singly_linked_list.py      # Beginner - singly linked list
│   ├── doubly_linked_list.py      # Beginner - doubly linked list
│   ├── circular_deque.py          # Beginner - fixed-capacity ring buffer
│   ├── intermediate/
│   │   ├── hash_table.py          # Intermediate - key-value store
│   │   └── binary_search_tree.py  # Intermediate - sorted tree
│   └── advanced/
│       ├── trie.py                # Advanced - prefix tree
│       └── graph.py               # Advanced - adjacency-list graph
├── algorithms/
│   ├── basics.py                  # Beginner - factorial, fib, prime, binary search
│   ├── intermediate/
│   │   ├── sorting.py             # Intermediate - 5 sorts
│   │   └── searching.py           # Intermediate - linear, binary
│   └── advanced/
│       ├── dynamic_programming.py # Advanced - fib, knapsack, coin change, LCS, LIS
│       └── graph_algorithms.py    # Advanced - dijkstra, kruskal, topo sort
└── __init__.py
```

## Beginner Level

### Data Structures
| Structure | File | Key Operations | Complexity |
|-----------|------|----------------|------------|
| Node | `data_structures/node.py` | building block | O(1) |
| Stack (LIFO) | `data_structures/stack.py` | push, pop, peek | O(1) |
| Queue (FIFO) | `data_structures/queue.py` | enqueue, dequeue, peek | O(1) |
| Singly Linked List | `data_structures/singly_linked_list.py` | prepend, append, insert_at, remove, reverse | O(1) ends, O(n) middle |
| Doubly Linked List | `data_structures/doubly_linked_list.py` | prepend, append, remove_node (O(1)), pop_back | O(1) |
| Circular Deque | `data_structures/circular_deque.py` | push_front, push_back, pop_front, pop_back | O(1) |

### Algorithms (`algorithms/basics.py`)
| Algorithm | Complexity |
|-----------|------------|
| Factorial (iterative & recursive) | O(n) |
| Fibonacci sequence | O(n) |
| Prime test (6k±1 optimization) | O(√n) |
| Power of two (bit trick) | O(1) |
| Linear search | O(n) |
| Binary search | O(log n) |

## Intermediate Level

### Data Structures
| Structure | File | Key Idea |
|-----------|------|----------|
| Hash Table | `data_structures/intermediate/hash_table.py` | separate chaining, auto-resize at load factor 0.75 |
| Binary Search Tree | `data_structures/intermediate/binary_search_tree.py` | 3 delete cases, in/pre/post-order, height |

### Algorithms
| Algorithm | File | Time | Space |
|-----------|------|------|-------|
| Bubble Sort | `sorting.py` | O(n²) | O(n) |
| Selection Sort | `sorting.py` | O(n²) | O(n) |
| Insertion Sort | `sorting.py` | O(n²) | O(n) |
| Merge Sort (stable) | `sorting.py` | O(n log n) | O(n) |
| Quick Sort (Lomuto) | `sorting.py` | O(n log n) avg | O(log n) |
| Linear Search | `searching.py` | O(n) | O(1) |
| Binary Search | `searching.py` | O(log n) | O(1) |
| First occurrence | `searching.py` | O(log n) | O(1) |

## Advanced Level

### Data Structures
| Structure | File | Use Case |
|-----------|------|----------|
| Trie | `data_structures/advanced/trie.py` | autocomplete, prefix queries |
| Graph | `data_structures/advanced/graph.py` | networks, BFS/DFS, cycles, shortest paths |

### Algorithms
| Algorithm | File | Time |
|-----------|------|------|
| Dijkstra | `graph_algorithms.py` | O((V+E) log V) |
| Kruskal MST | `graph_algorithms.py` | O(E log E) |
| Topological Sort | `graph_algorithms.py` | O(V + E) |
| Fibonacci (tabulation) | `dynamic_programming.py` | O(n) |
| Fibonacci (memoization) | `dynamic_programming.py` | O(n) |
| Climbing Stairs | `dynamic_programming.py` | O(n) |
| Knapsack 0/1 | `dynamic_programming.py` | O(n × capacity) |
| Coin Change | `dynamic_programming.py` | O(amount × coins) |
| Longest Common Subsequence | `dynamic_programming.py` | O(n × m) |
| Longest Increasing Subsequence | `dynamic_programming.py` | O(n²) |

## How to Run

Prerequisites: **Python 3.10+**.

```bash
# Import a module from the project root
python -c "import sys; sys.path.insert(0, 'Python'); from Python.data_structures.stack import Stack; s = Stack(); s.push(1); print(s.pop())"

# Or with PYTHONPATH
PYTHONPATH=. python -c "from Python.data_structures.stack import Stack; ..."
```

## Author

Ariori Abdulrafiu
