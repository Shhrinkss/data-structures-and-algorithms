"""Binary search tree (BST).

Rule I follow everywhere below: values smaller than a node go to its
left subtree, larger values go to its right subtree. Duplicate values
are ignored, so each value is stored only once.
"""


class _Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self, values=None):
        self.root = None
        self._size = 0
        for value in values or []:
            self.insert(value)

    def insert(self, value):
        """Insert a value. Return False if it was already present."""
        if self.root is None:
            self.root = _Node(value)
            self._size += 1
            return True
        current = self.root
        while True:
            if value == current.value:
                return False
            if value < current.value:
                if current.left is None:
                    current.left = _Node(value)
                    self._size += 1
                    return True
                current = current.left
            else:
                if current.right is None:
                    current.right = _Node(value)
                    self._size += 1
                    return True
                current = current.right

    def search(self, value):
        current = self.root
        while current is not None:
            if value == current.value:
                return True
            current = current.left if value < current.value else current.right
        return False

    __contains__ = search

    def delete(self, value):
        """Delete a value. Return True if it was present."""
        if value not in self:
            return False
        self.root = self._delete(self.root, value)
        self._size -= 1
        return True

    def _delete(self, node, value):
        if node is None:
            return None
        if value < node.value:
            node.left = self._delete(node.left, value)
        elif value > node.value:
            node.right = self._delete(node.right, value)
        else:
            # Found it. The tricky case is a node with two children:
            # replace it with the smallest value from its right subtree
            # (that keeps the BST rule true), then delete that value.
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left
            successor = node.right
            while successor.left is not None:
                successor = successor.left
            node.value = successor.value
            node.right = self._delete(node.right, successor.value)
        return node

    def inorder(self):
        """Left, node, right. For a BST this gives sorted order."""
        result = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, node, result):
        if node is not None:
            self._inorder(node.left, result)
            result.append(node.value)
            self._inorder(node.right, result)

    def preorder(self):
        """Node, left, right."""
        result = []
        self._preorder(self.root, result)
        return result

    def _preorder(self, node, result):
        if node is not None:
            result.append(node.value)
            self._preorder(node.left, result)
            self._preorder(node.right, result)

    def postorder(self):
        """Left, right, node."""
        result = []
        self._postorder(self.root, result)
        return result

    def _postorder(self, node, result):
        if node is not None:
            self._postorder(node.left, result)
            self._postorder(node.right, result)
            result.append(node.value)

    def minimum(self):
        if self.root is None:
            raise ValueError("minimum of empty tree")
        current = self.root
        while current.left is not None:
            current = current.left
        return current.value

    def maximum(self):
        if self.root is None:
            raise ValueError("maximum of empty tree")
        current = self.root
        while current.right is not None:
            current = current.right
        return current.value

    def height(self):
        """Height in edges. An empty tree has height -1, one node has 0."""
        return self._height(self.root)

    def _height(self, node):
        if node is None:
            return -1
        return 1 + max(self._height(node.left), self._height(node.right))

    def is_empty(self):
        return self._size == 0

    def __len__(self):
        return self._size
