# Sum of Leaf Nodes

'''
class Node:
    def __init__(self, val):
        self.right = None
        self.data = val
        self.left = None
'''        

class Solution:
    def leafSum(self, root):
        #code here
        res = []
        def leafNodes(root):
            if root is None:
                return None
            if root.left is None and root.right is None:
                res.append(root.data)
            leafNodes(root.left)
            leafNodes(root.right)
        leafNodes(root)
        return sum(res)
