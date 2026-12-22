"""Searching algorithms.

Binary search only works on a sorted list. It checks the middle
value and throws away half of the list each time, which is why it
is O(log n) instead of O(n).
"""


def linear_search(values, target):
    """Check values one by one. Works on any list."""
    for index, value in enumerate(values):
        if value == target:
            return index
    return -1


def binary_search(values, target):
    """Return an index of `target` in a sorted list, or -1.

    If the target appears more than once, this may return any of
    its positions. Use first_occurrence / last_occurrence if the
    exact position matters.
    """
    low = 0
    high = len(values) - 1
    while low <= high:
        middle = (low + high) // 2
        if values[middle] == target:
            return middle
        if values[middle] < target:
            low = middle + 1
        else:
            high = middle - 1
    return -1


def first_occurrence(values, target):
    """Index of the first copy of `target` in a sorted list, or -1."""
    low = 0
    high = len(values) - 1
    answer = -1
    while low <= high:
        middle = (low + high) // 2
        if values[middle] == target:
            answer = middle
            high = middle - 1  # keep looking on the left side
        elif values[middle] < target:
            low = middle + 1
        else:
            high = middle - 1
    return answer


def last_occurrence(values, target):
    """Index of the last copy of `target` in a sorted list, or -1."""
    low = 0
    high = len(values) - 1
    answer = -1
    while low <= high:
        middle = (low + high) // 2
        if values[middle] == target:
            answer = middle
            low = middle + 1  # keep looking on the right side
        elif values[middle] < target:
            low = middle + 1
        else:
            high = middle - 1
    return answer
