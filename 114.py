# Maximum Level in Binary Tree

''' Binary Tree Node Structure
class Node:
    def __init__(self, val):
        self.right = None
        self.data = val
        self.left = None'''


class Solution:

    def maxLevel(self, root: "Node") -> int:
        if root is None:
            return 0
        left = self.maxLevel(root.left)
        right = self.maxLevel(root.right)
        return 1 + max(left ,right)
