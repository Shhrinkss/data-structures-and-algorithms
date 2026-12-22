# Data Structures and Algorithms in Python

This is my DSA practice, implemented from scratch while learning.
I am studying data structures and algorithms in college, and I made
this repo to write each topic in my own code instead of only reading
about it. The comments explain my thinking, so future-me can revise
from them before exams.

Everything uses only the Python standard library.

## What is inside

| File | What I practised |
| --- | --- |
| `src/linked_list.py` | Singly linked list with head/tail pointers, insert, delete, search, reverse |
| `src/stack.py` | Stack (push, pop, peek) |
| `src/queue.py` | Queue (enqueue, dequeue) without the O(n) `pop(0)` problem |
| `src/binary_search_tree.py` | BST insert, search, delete, inorder/preorder/postorder traversal |
| `src/heap.py` | Min-heap from scratch, plus a priority queue built on it |
| `src/graph.py` | Adjacency-list graph, BFS, DFS, Dijkstra shortest path |
| `src/sorting.py` | Bubble, insertion, merge, quick and heap sort |
| `src/searching.py` | Linear search, binary search, first/last occurrence |
| `src/dp_problems.py` | Fibonacci (memoisation and tabulation), coin change, longest common subsequence, 0/1 knapsack |

A few choices I made while writing these:

- Sorting functions return a new list and never change the input.
- The BST ignores duplicate values, so each value is stored once.
- Dijkstra returns distances only for reachable vertices, and
  `shortest_path` returns `(None, [])` when there is no route.

## Complexity notes

These are the average/typical cases I noted down while learning.
For the BST, "average" assumes the tree stays reasonably balanced;
inserting already-sorted values makes it behave like a linked list.

| Structure / algorithm | Operation | Time | Extra space |
| --- | --- | --- | --- |
| Linked list | append / prepend | O(1) | O(1) |
| Linked list | search / get by index | O(n) | O(1) |
| Stack | push / pop / peek | O(1) | O(1) |
| Queue | enqueue / dequeue | O(1) amortised | O(1) |
| Binary search tree | search / insert / delete | O(log n) average, O(n) worst | O(1), traversal O(n) |
| Min-heap | push / pop | O(log n) | O(1) |
| Min-heap | peek | O(1) | O(1) |
| Min-heap | build from a list (heapify) | O(n) | O(1) |
| Graph BFS / DFS | full traversal | O(V + E) | O(V) |
| Dijkstra (with heap) | all distances | O((V + E) log V) | O(V) |
| Bubble sort | sort | O(n^2), O(n) if already sorted | O(n) for the copy |
| Insertion sort | sort | O(n^2), O(n) if nearly sorted | O(n) for the copy |
| Merge sort | sort | O(n log n) | O(n) |
| Quick sort | sort | O(n log n) average, O(n^2) worst | O(n) in my version |
| Heap sort | sort | O(n log n) | O(n) for the copy |
| Binary search | search in sorted list | O(log n) | O(1) |
| Fibonacci (DP) | nth number | O(n) | O(n) memo, O(1) tabulation |
| Coin change | amount `a`, `c` coins | O(a * c) | O(a) |
| Longest common subsequence | strings of length m, n | O(m * n) | O(m * n) |
| 0/1 knapsack | `n` items, capacity `w` | O(n * w) | O(w) |

## Setup

You need Python 3.10 or newer. There are no runtime dependencies.
The tests use pytest:

```bash
python -m venv .venv
source .venv/bin/activate   # on Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

Run the small demo:

```bash
python examples/demo.py
```

Output:

```text
Linked list: [5, 10, 20, 30]
BST inorder (sorted): [1, 3, 6, 8, 10]
Merge sort: [5, 2, 9, 1, 7] -> [1, 2, 5, 7, 9]
Binary search for 7: index 3
Shortest path A to D: A -> C -> B -> D (distance 8)
Fibonacci(10): 55
Coins for 11 using [1, 2, 5]: 3
```

Or use the modules in your own code, from the repo root:

```python
from src.linked_list import LinkedList
from src.sorting import quick_sort

linked = LinkedList([1, 2, 3])
linked.append(4)
print(linked.to_list())      # [1, 2, 3, 4]
print(quick_sort([5, 2, 9])) # [2, 5, 9]
```

## Running the tests

```bash
python -m pytest
```

The tests cover every module, including empty inputs, duplicates
and values that are not found.

## Project structure

```text
data-structures-and-algorithms/
├── examples/
│   └── demo.py
├── src/
│   ├── __init__.py
│   ├── binary_search_tree.py
│   ├── dp_problems.py
│   ├── graph.py
│   ├── heap.py
│   ├── linked_list.py
│   ├── queue.py
│   ├── searching.py
│   ├── sorting.py
│   └── stack.py
├── tests/
│   ├── conftest.py
│   ├── test_bst_heap.py
│   ├── test_dp_problems.py
│   ├── test_graph.py
│   ├── test_linked_list.py
│   ├── test_sorting_searching.py
│   └── test_stack_queue.py
├── LICENSE
├── README.md
└── requirements.txt
```

## Author

Rinku Kumawat — second-year BCA student at Avantika University, Ujjain.
I am learning Python and DSA, and I will keep adding topics here as
I study them.
