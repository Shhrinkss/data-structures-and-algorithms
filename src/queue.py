"""Queue (first in, first out).

I did not use list.pop(0) here because that shifts every remaining
item and makes dequeue O(n). Instead I keep a head index pointing at
the front, and clean up the used part of the list now and then.
"""


class Queue:
    def __init__(self, values=None):
        self._items = list(values or [])
        self._head = 0  # index of the front item

    def enqueue(self, value):
        self._items.append(value)

    def dequeue(self):
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        value = self._items[self._head]
        self._items[self._head] = None  # let the old value be collected
        self._head += 1
        # Occasionally drop the dead part so the list does not grow forever.
        if self._head > 32 and self._head * 2 >= len(self._items):
            self._items = self._items[self._head:]
            self._head = 0
        return value

    def peek(self):
        """Look at the front value without removing it."""
        if self.is_empty():
            raise IndexError("peek at empty queue")
        return self._items[self._head]

    # front() is just another common name for the same thing.
    front = peek

    def is_empty(self):
        return len(self) == 0

    def to_list(self):
        """Values from front to back."""
        return self._items[self._head:]

    def __len__(self):
        return len(self._items) - self._head

    def __iter__(self):
        return iter(self.to_list())

    def __repr__(self):
        return f"Queue({self.to_list()!r})"
