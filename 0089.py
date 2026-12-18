# Inorder Traversal

''' Structure of Binary Tree Node
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
'''

class Solution:
    def inOrder(self, root):
        res = []
        def inorder(root):
            if root is None:
                return 
            inorder(root.left)
            res.append(root.data)
            inorder(root.right)
        inorder(root)
        return res
