# Count Leaves in Binary Tree

''' Binary Tree node Structure 
class Node:
    def __init__(self, val):
        self.right = None
        self.data = val
        self.left = None
'''

class Solution:
    def countLeaves(self, root):
        # code here
        if root is None:
            return 0
        if root.left is None and root.right is None:
            return 1
        return self.countLeaves(root.left) + self.countLeaves(root.right)
