# Sum of Binary Tree

'''
Definition for Node
class Node:
    def __init__(self, val):
        self.right = None
        self.data = val
        self.left = None
'''        

class Solution:
    def sumBT(self, root):
        #code here
        res = []
        def preorder(root):
            if root is None:
                return 0
            res.append(root.data)
            preorder(root.left)
            preorder(root.right)
        preorder(root)
        return sum(res)
