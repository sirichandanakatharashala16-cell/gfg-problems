# Symmetric Tree

''' Structure of binary tree node
class Node:
    def __init__(self, val):
        self.data = val
        self.right = None
        self.left = None
'''

class Solution:
    def isSymmetric(self, root):
        # code here
        if root is None:
            return True
        return self.search(root.left,root.right)
    def search(self,r1,r2):
        if r1 is None and r2 is None:
            return True
        if r1 is None or r2 is None:
            return False
        if r1.data != r2.data:
            return False
        return self.search(r1.left,r2.right) and self.search(r2.left,r1.right)
