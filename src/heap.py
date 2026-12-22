"""Min-heap and a small priority queue built on top of it.

The heap is stored in a list. For the item at index i, its children
are at 2*i + 1 and 2*i + 2, and its parent is at (i - 1) // 2.
The smallest value is always at index 0.
"""


class MinHeap:
    def __init__(self, values=None):
        self._items = list(values or [])
        # Heapify: sift down from the last parent up to the root.
        # This builds a heap in O(n) instead of pushing one by one.
        for index in range(len(self._items) // 2 - 1, -1, -1):
            self._sift_down(index)

    def push(self, value):
        self._items.append(value)
        self._sift_up(len(self._items) - 1)

    def pop(self):
        """Remove and return the smallest value."""
        if self.is_empty():
            raise IndexError("pop from empty heap")
        smallest = self._items[0]
        last = self._items.pop()
        if self._items:
            # Move the last item to the root, then let it sink down.
            self._items[0] = last
            self._sift_down(0)
        return smallest

    def peek(self):
        if self.is_empty():
            raise IndexError("peek at empty heap")
        return self._items[0]

    def is_empty(self):
        return len(self._items) == 0

    def to_list(self):
        """A copy of the internal list (heap order, not sorted order)."""
        return list(self._items)

    def _sift_up(self, index):
        while index > 0:
            parent = (index - 1) // 2
            if self._items[index] >= self._items[parent]:
                break
            self._items[index], self._items[parent] = (
                self._items[parent],
                self._items[index],
            )
            index = parent

    def _sift_down(self, index):
        size = len(self._items)
        while True:
            smallest = index
            left = 2 * index + 1
            right = 2 * index + 2
            if left < size and self._items[left] < self._items[smallest]:
                smallest = left
            if right < size and self._items[right] < self._items[smallest]:
                smallest = right
            if smallest == index:
                break
            self._items[index], self._items[smallest] = (
                self._items[smallest],
                self._items[index],
            )
            index = smallest

    def __len__(self):
        return len(self._items)


class PriorityQueue:
    """Smallest priority number comes out first.

    Items with the same priority come out in the order they were
    added. I keep a counter for that, and it also stops Python from
    trying to compare the items themselves (which may not be
    comparable, for example two dicts).
    """

    def __init__(self):
        self._heap = MinHeap()
        self._counter = 0

    def push(self, item, priority):
        self._heap.push((priority, self._counter, item))
        self._counter += 1

    def pop(self):
        if self.is_empty():
            raise IndexError("pop from empty priority queue")
        _priority, _counter, item = self._heap.pop()
        return item

    def peek(self):
        if self.is_empty():
            raise IndexError("peek at empty priority queue")
        return self._heap.peek()[2]

    def is_empty(self):
        return self._heap.is_empty()

    def __len__(self):
        return len(self._heap)
