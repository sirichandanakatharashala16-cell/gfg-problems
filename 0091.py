# Postorder Traversal

''' Structure of Binary Tree Node
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
'''

class Solution:
    def postOrder(self, root):
        # code here
        res = []
        def postorder(root):
            if root is None:
                return
            postorder(root.left)
            postorder(root.right)
            res.append(root.data)
        postorder(root)
        return res
