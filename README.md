# Basic Data Structures and Algorithms

A collection of fundamental data structures and algorithms
implemented in Python from scratch.

This repository is a personal learning project focused on
understanding how data structures and algorithms work internally,
rather than simply relying on built-in libraries.

## Implementations

### Data Structures

| Data Structure | Supported Operations |
| --- | --- |
| Singly Linked List | Append, prepend, delete |
| Binary Search Tree | Insert, delete, search, inorder traversal |
| Binary Min Heap | Insert, extract minimum |
| Weighted Directed Graph | Add edge, graph traversal, shortest paths |

### Algorithms

**Sorting**
- Bubble Sort
- Merge Sort
- Quick Sort (randomized pivot)
- Heap Sort

**Graph Algorithms**
- Breadth-First Search (BFS)
- Depth-First Search (Recursive)
- Depth-First Search (Iterative using a stack)
- Dijkstra's Shortest Path Algorithm
- DFS-based Topological Sort

**Backtracking**
- Permutation generation

## Repository Structure

```text
basic_data_structures/
└── python/
    ├── backtrack.py
    ├── binarytree.py
    ├── graph_w_dijkstra_bfs_dfs.py
    ├── heap.py
    ├── linkedlist.py
    └── sort.py
```

## Time Complexity

### Data Structures

| Data Structure | Operation | Time Complexity |
| --- | --- | --- |
| Linked List | Prepend | O(1) |
| Linked List | Append | O(n) |
| Linked List | Delete | O(n) |
| Binary Search Tree | Insert | O(h) |
| Binary Search Tree | Delete | O(h) |
| Binary Search Tree | Search | O(n) |
| Binary Search Tree | Inorder Traversal | O(n) |
| Min Heap | Insert | O(log n) |
| Min Heap | Extract Minimum | O(log n) |

Where `n` is the number of elements and `h` is the height
of the binary search tree.

### Sorting Algorithms

| Algorithm | Best Case | Average Case | Worst Case |
| --- | --- | --- | --- |
| Bubble Sort | O(n) | O(n²) | O(n²) |
| Merge Sort | O(n log n) | O(n log n) | O(n log n) |
| Quick Sort | O(n log n) | O(n log n) | O(n²) |
| Heap Sort | O(n log n)* | O(n log n) | O(n log n) |

*The heap sort best-case bound is a general upper bound;
inputs with equal elements can take linear time in this implementation.

## Getting Started

### Prerequisites

- Python 3
- No external dependencies required

### Installation

Clone the repository:

```bash
git clone https://github.com/smogemonkey/basic_data_structures.git
cd basic_data_structures
```

### Running Examples and Tests

Each data structure can be executed independently.

```bash
python3 python/linkedlist.py
python3 python/binarytree.py
python3 python/heap.py
python3 python/graph_w_dijkstra_bfs_dfs.py
python3 python/sort.py
python3 python/backtrack.py
```

Several implementations include assertion-based test cases
covering common operations and selected edge cases.

## Usage Examples

### Binary Search Tree

```python
from python.binarytree import BinaryTree

tree = BinaryTree()

for value in [10, 5, 15, 3, 7]:
    tree.insert(value)

print(tree.inorder())
# Output: [3, 5, 7, 10, 15]

print(tree.search(7))
# Output: True

tree.delete(5)
```

### Graph and Dijkstra's Algorithm

```python
from python.graph_w_dijkstra_bfs_dfs import Graph

graph = Graph()

graph.add_edge("A", "B", 4)
graph.add_edge("A", "C", 2)
graph.add_edge("C", "B", 1)

distances = graph.dijkstra("A")

print(distances)
# Result: {'B': 3, 'A': 0, 'C': 2}
```

Dijkstra's algorithm assumes non-negative edge weights.
Topological sort assumes a directed acyclic graph (DAG).

## Learning Objectives

- Understand the internal mechanics of fundamental data structures.
- Analyze time and space complexity.
- Practice recursive and iterative problem-solving techniques.
- Understand the trade-offs between different implementations.
- Build a strong foundation for competitive programming
  and software engineering.

## Current Limitations

This repository is intended for educational purposes.

Some implementations do not yet handle all edge cases,
such as deleting a non-existent element, extracting from
an empty heap, or detecting cycles during topological sorting.

## Roadmap

### Additional Data Structures

- [ ] Stack
- [ ] Queue and Deque
- [ ] Doubly Linked List
- [ ] Hash Table
- [ ] AVL Tree
- [ ] Trie
- [ ] Disjoint Set Union
- [ ] Segment Tree
- [ ] Fenwick Tree

### Additional Algorithms

- [ ] Binary Search
- [ ] Insertion Sort
- [ ] Selection Sort
- [ ] Bellman-Ford Algorithm
- [ ] Floyd-Warshall Algorithm
- [ ] Minimum Spanning Tree (Prim's and Kruskal's)
- [ ] Kahn's Topological Sort
- [ ] Dynamic Programming

## Author

[smogemonkey](https://github.com/smogemonkey)