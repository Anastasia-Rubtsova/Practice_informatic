class _Node:
    def __init__(self, key):
        self.data = key
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, key):
        if self.root is None:
            self.root = _Node(key)
            return
        cur = self.root
        while True:
            if key == cur.data:
                return
            if key < cur.data:
                if cur.left is None:
                    cur.left = _Node(key)
                    return
                cur = cur.left
            else:
                if cur.right is None:
                    cur.right = _Node(key)
                    return
                cur = cur.right

    def search(self, key):
        cur = self.root
        while cur is not None:
            if key == cur.data:
                return True
            if key < cur.data:
                cur = cur.left
            else:
                cur = cur.right
        return False

    def inorder(self):
        result = []

        def walk(node):
            if node is None:
                return
            walk(node.left)
            result.append(node.data)
            walk(node.right)

        walk(self.root)
        return result
