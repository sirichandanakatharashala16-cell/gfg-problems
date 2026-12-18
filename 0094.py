# Size of Binary Tree

"""
Definition for Node
class Node:
    def _init_(self,val):
        self.data = val
        self.left = None
        self.right = None
"""
class Solution:
    def getSize(self, root):
        # code here
        res = []
        def size(root):
            if root is None:
                return
            res.append(root.data)
            size(root.left)
            size(root.right)
        size(root)
        return len(res)
