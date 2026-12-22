"""Stack (last in, first out).

A Python list already works well as a stack, so this is mostly a
small wrapper with clear method names: push, pop and peek.
"""


class Stack:
    def __init__(self, values=None):
        # The top of the stack is the end of this list.
        self._items = list(values or [])

    def push(self, value):
        self._items.append(value)

    def pop(self):
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self):
        """Look at the top value without removing it."""
        if self.is_empty():
            raise IndexError("peek at empty stack")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def to_list(self):
        """Values from bottom to top."""
        return list(self._items)

    def __len__(self):
        return len(self._items)

    def __iter__(self):
        return iter(self._items)

    def __repr__(self):
        return f"Stack({self._items!r})"
