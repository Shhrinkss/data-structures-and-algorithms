import pytest

from src.searching import (
    binary_search,
    first_occurrence,
    last_occurrence,
    linear_search,
)
from src.sorting import (
    bubble_sort,
    heap_sort,
    insertion_sort,
    merge_sort,
    quick_sort,
)

SORTS = [bubble_sort, insertion_sort, merge_sort, quick_sort, heap_sort]
CASES = [
    [],
    [1],
    [3, 1, 2],
    [5, 5, 1, 5, 2],
    [9, 7, 5, 3, 1],
    [1, 2, 3, 4],
    [-3, 0, -10, 7, 7],
]


@pytest.mark.parametrize("sort", SORTS)
@pytest.mark.parametrize("values", CASES)
def test_sorts(sort, values):
    assert sort(values) == sorted(values)


@pytest.mark.parametrize("sort", SORTS)
def test_sorts_do_not_change_input(sort):
    values = [3, 1, 2]
    sort(values)
    assert values == [3, 1, 2]


def test_binary_search():
    values = [1, 3, 5, 7, 9]
    assert binary_search(values, 5) == 2
    assert binary_search(values, 1) == 0
    assert binary_search(values, 9) == 4
    assert binary_search(values, 4) == -1
    assert binary_search([], 4) == -1


def test_first_and_last_occurrence():
    values = [1, 2, 2, 2, 3]
    assert first_occurrence(values, 2) == 1
    assert last_occurrence(values, 2) == 3
    assert first_occurrence(values, 9) == -1
    assert last_occurrence(values, 9) == -1
    assert first_occurrence([], 1) == -1
    assert last_occurrence([], 1) == -1


def test_linear_search():
    assert linear_search([4, 8, 4], 8) == 1
    assert linear_search([4, 8], 9) == -1
    assert linear_search([], 9) == -1
