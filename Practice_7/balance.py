def height(root):
    if root is None:
        return 0
    return 1 + max(height(root.left), height(root.right))


def is_balanced(root):
    if root is None:
        return True
    diff = abs(height(root.left) - height(root.right))
    return diff <= 1 and is_balanced(root.left) and is_balanced(root.right)
