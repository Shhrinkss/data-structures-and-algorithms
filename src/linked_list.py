"""Singly linked list, implemented from scratch.

I wrote this to understand how nodes and pointers actually work,
instead of just using a Python list for everything.
"""


class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    """A simple singly linked list.

    Values can repeat. Indexing starts at 0, like a normal list.
    """

    def __init__(self, values=None):
        self.head = None
        self.tail = None
        self._size = 0
        for value in values or []:
            self.append(value)

    def append(self, value):
        """Add a value at the end. O(1) because I keep a tail pointer."""
        node = Node(value)
        if self.tail is None:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self._size += 1

    def prepend(self, value):
        """Add a value at the start. O(1)."""
        node = Node(value)
        node.next = self.head
        self.head = node
        if self.tail is None:
            self.tail = node
        self._size += 1

    def insert(self, index, value):
        """Insert so that `value` ends up at `index`."""
        if index < 0 or index > self._size:
            raise IndexError("index out of range")
        if index == 0:
            self.prepend(value)
            return
        if index == self._size:
            self.append(value)
            return
        previous = self._node_at(index - 1)
        node = Node(value)
        node.next = previous.next
        previous.next = node
        self._size += 1

    def delete(self, value):
        """Delete the first occurrence of `value`. Return True if found."""
        previous = None
        current = self.head
        while current is not None:
            if current.value == value:
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next
                if current is self.tail:
                    self.tail = previous
                self._size -= 1
                return True
            previous = current
            current = current.next
        return False

    def search(self, value):
        """Return the index of the first occurrence, or -1 if not present."""
        current = self.head
        index = 0
        while current is not None:
            if current.value == value:
                return index
            current = current.next
            index += 1
        return -1

    def get(self, index):
        return self._node_at(index).value

    def reverse(self):
        """Reverse the list in place by flipping each next pointer."""
        previous = None
        current = self.head
        self.tail = self.head
        while current is not None:
            next_node = current.next
            current.next = previous
            previous = current
            current = next_node
        self.head = previous

    def to_list(self):
        return list(self)

    def is_empty(self):
        return self._size == 0

    def _node_at(self, index):
        if index < 0 or index >= self._size:
            raise IndexError("index out of range")
        current = self.head
        for _ in range(index):
            current = current.next
        return current

    def __len__(self):
        return self._size

    def __iter__(self):
        current = self.head
        while current is not None:
            yield current.value
            current = current.next

    def __contains__(self, value):
        return self.search(value) != -1

    def __repr__(self):
        return f"LinkedList({self.to_list()!r})"
