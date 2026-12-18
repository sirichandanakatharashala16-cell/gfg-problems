# Identical Trees

'''
class Node:
    def _init_(self, val):
        self.data = val
        self.right = None
        self.left = None
'''

class Solution:
    def isIdentical(self, r1, r2):
        # code here
        list1 = []
        list2 = []
        def preorder(root,result):
            if root is None:
                return 
            result.append(root.data)
            preorder(root.left,result)
            preorder(root.right,result)
        preorder(r1,list1)
        preorder(r2,list2)
        return list1 == list2
        
