"""A small demo of a few things from src/.

Run it from the repo root:
    python examples/demo.py
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.binary_search_tree import BinarySearchTree
from src.dp_problems import coin_change, fibonacci_tabulation
from src.graph import Graph
from src.linked_list import LinkedList
from src.searching import binary_search
from src.sorting import merge_sort


def main():
    linked = LinkedList([10, 20, 30])
    linked.prepend(5)
    print("Linked list:", linked.to_list())

    tree = BinarySearchTree([8, 3, 10, 1, 6])
    print("BST inorder (sorted):", tree.inorder())

    numbers = [5, 2, 9, 1, 7]
    sorted_numbers = merge_sort(numbers)
    print("Merge sort:", numbers, "->", sorted_numbers)
    print("Binary search for 7:", "index", binary_search(sorted_numbers, 7))

    graph = Graph()
    graph.add_edge("A", "B", 4)
    graph.add_edge("A", "C", 2)
    graph.add_edge("C", "B", 1)
    graph.add_edge("B", "D", 5)
    distance, path = graph.shortest_path("A", "D")
    print("Shortest path A to D:", " -> ".join(path), f"(distance {distance})")

    print("Fibonacci(10):", fibonacci_tabulation(10))
    print("Coins for 11 using [1, 2, 5]:", coin_change([1, 2, 5], 11))


if __name__ == "__main__":
    main()
