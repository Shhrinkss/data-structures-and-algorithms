import pytest

from src.linked_list import LinkedList


def test_empty_list():
    linked = LinkedList()
    assert linked.is_empty()
    assert len(linked) == 0
    assert linked.to_list() == []
    assert linked.search(10) == -1
    assert linked.delete(10) is False


def test_append_and_prepend():
    linked = LinkedList()
    linked.append(2)
    linked.append(3)
    linked.prepend(1)
    assert linked.to_list() == [1, 2, 3]
    assert len(linked) == 3


def test_build_from_values_and_iterate():
    linked = LinkedList([5, 5, 7])
    assert list(linked) == [5, 5, 7]
    assert 5 in linked
    assert 9 not in linked


def test_insert():
    linked = LinkedList([1, 3])
    linked.insert(1, 2)
    linked.insert(0, 0)
    linked.insert(4, 4)
    assert linked.to_list() == [0, 1, 2, 3, 4]
    with pytest.raises(IndexError):
        linked.insert(99, 5)


def test_delete_first_occurrence_only():
    linked = LinkedList([1, 2, 2, 3])
    assert linked.delete(2) is True
    assert linked.to_list() == [1, 2, 3]
    assert linked.delete(99) is False


def test_delete_head_and_tail_then_append():
    linked = LinkedList([1, 2, 3])
    linked.delete(1)
    linked.delete(3)
    linked.append(4)
    assert linked.to_list() == [2, 4]


def test_search_and_get():
    linked = LinkedList([10, 20, 20, 30])
    assert linked.search(20) == 1
    assert linked.search(99) == -1
    assert linked.get(3) == 30
    with pytest.raises(IndexError):
        linked.get(4)


def test_reverse():
    linked = LinkedList([1, 2, 3])
    linked.reverse()
    assert linked.to_list() == [3, 2, 1]
    linked.append(0)
    assert linked.to_list() == [3, 2, 1, 0]
    empty = LinkedList()
    empty.reverse()
    assert empty.to_list() == []
