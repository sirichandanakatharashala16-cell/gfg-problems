# Minimum in BST

"""
Definition for Node
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
"""

class Solution:
    def minValue(self, root):
        # code here
        if root is None:
            return -1
        min_val = root.data
        def dfs(node):
            nonlocal min_val
            if node is None:
                return 0
            if node.data < min_val:
                min_val = node.data
            dfs(node.left)
            dfs(node.right)
        dfs(root)
        return min_val
