# Count Internal Nodes in Tree


# Binary Tree Node Structure
'''class Node:
    def __init__(self, val):
        self.right = None
        self.data = val
        self.left = None
'''

class Solution:
    def countNonLeafNodes(self, root):
        # code here
        res =[]
        def count(root):
            if root is None:
                return 
            if root.left is not None or root.right is not None:
                res.append(root.data)
            count(root.left)
            count(root.right)
        count(root)
        return len(res)
