import pytest

from src.binary_search_tree import BinarySearchTree
from src.heap import MinHeap, PriorityQueue


def test_bst_insert_and_search():
    tree = BinarySearchTree([8, 3, 10, 1, 6, 14])
    assert len(tree) == 6
    assert tree.search(6) is True
    assert 14 in tree
    assert tree.search(7) is False


def test_bst_duplicates_ignored():
    tree = BinarySearchTree([5, 5, 5])
    assert len(tree) == 1
    assert tree.insert(5) is False


def test_bst_traversals():
    tree = BinarySearchTree([8, 3, 10, 1, 6])
    assert tree.inorder() == [1, 3, 6, 8, 10]
    assert tree.preorder() == [8, 3, 1, 6, 10]
    assert tree.postorder() == [1, 6, 3, 10, 8]


def test_bst_empty():
    tree = BinarySearchTree()
    assert tree.is_empty()
    assert tree.inorder() == []
    assert tree.height() == -1
    assert tree.delete(1) is False
    with pytest.raises(ValueError):
        tree.minimum()


def test_bst_min_max_height():
    tree = BinarySearchTree([8, 3, 10, 1, 6, 14, 4])
    assert tree.minimum() == 1
    assert tree.maximum() == 14
    assert tree.height() == 3


def test_bst_delete_leaf_one_child_and_two_children():
    tree = BinarySearchTree([8, 3, 10, 1, 6, 14, 4, 7])
    assert tree.delete(1) is True          # leaf
    assert tree.delete(14) is True         # leaf on the other side
    assert tree.delete(3) is True          # node with two children
    assert tree.inorder() == [4, 6, 7, 8, 10]
    assert tree.delete(99) is False
    assert len(tree) == 5


def test_min_heap_pops_in_order():
    heap = MinHeap([5, 1, 4, 1, 3])
    assert heap.peek() == 1
    assert [heap.pop() for _ in range(5)] == [1, 1, 3, 4, 5]
    assert heap.is_empty()


def test_min_heap_push():
    heap = MinHeap()
    for value in [9, 2, 7, 2]:
        heap.push(value)
    assert len(heap) == 4
    assert heap.pop() == 2
    assert heap.pop() == 2


def test_min_heap_empty_errors():
    heap = MinHeap()
    with pytest.raises(IndexError):
        heap.pop()
    with pytest.raises(IndexError):
        heap.peek()


def test_priority_queue_order_and_ties():
    queue = PriorityQueue()
    queue.push("low", priority=5)
    queue.push("urgent", priority=1)
    queue.push("also urgent", priority=1)
    assert queue.peek() == "urgent"
    assert queue.pop() == "urgent"
    assert queue.pop() == "also urgent"  # same priority: first added first out
    assert queue.pop() == "low"
    assert queue.is_empty()
