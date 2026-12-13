def is_bst(root, low=None, high=None):
    if root is None:
        return True
    if low is not None and root.data <= low:
        return False
    if high is not None and root.data >= high:
        return False
    return (is_bst(root.left, low, root.data) and
            is_bst(root.right, root.data, high))