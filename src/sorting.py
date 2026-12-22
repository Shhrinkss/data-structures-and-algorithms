"""Sorting algorithms.

Every function takes a list and returns a new sorted list.
The input list is never changed, which makes testing easier.
"""


def bubble_sort(values):
    """Compare neighbours and swap them if they are in the wrong order."""
    result = list(values)
    n = len(result)
    for end in range(n - 1, 0, -1):
        swapped = False
        for i in range(end):
            if result[i] > result[i + 1]:
                result[i], result[i + 1] = result[i + 1], result[i]
                swapped = True
        if not swapped:
            break  # already sorted, no need for more passes
    return result


def insertion_sort(values):
    """Take each value and insert it into the sorted part on the left."""
    result = list(values)
    for i in range(1, len(result)):
        key = result[i]
        j = i - 1
        while j >= 0 and result[j] > key:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = key
    return result


def merge_sort(values):
    """Split the list in half, sort each half, then merge them."""
    values = list(values)
    if len(values) <= 1:
        return values
    middle = len(values) // 2
    left = merge_sort(values[:middle])
    right = merge_sort(values[middle:])
    return _merge(left, right)


def _merge(left, right):
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:  # <= keeps equal values in order (stable)
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def quick_sort(values):
    """Pick a pivot, put smaller values on the left, larger on the right,
    then sort both sides. I use the middle value as the pivot so that
    already-sorted input does not become the worst case."""
    values = list(values)
    if len(values) <= 1:
        return values
    pivot = values[len(values) // 2]
    smaller = [v for v in values if v < pivot]
    equal = [v for v in values if v == pivot]
    larger = [v for v in values if v > pivot]
    return quick_sort(smaller) + equal + quick_sort(larger)


def heap_sort(values):
    """Build a max-heap in a copy of the list, then repeatedly move
    the largest value (at index 0) to the end."""
    result = list(values)
    n = len(result)
    for index in range(n // 2 - 1, -1, -1):
        _sift_down(result, index, n)
    for end in range(n - 1, 0, -1):
        result[0], result[end] = result[end], result[0]
        _sift_down(result, 0, end)
    return result


def _sift_down(items, index, size):
    while True:
        largest = index
        left = 2 * index + 1
        right = 2 * index + 2
        if left < size and items[left] > items[largest]:
            largest = left
        if right < size and items[right] > items[largest]:
            largest = right
        if largest == index:
            break
        items[index], items[largest] = items[largest], items[index]
        index = largest
