# Find Max Node in the tree 

class Node:
    def __init__(self,val,left=None,right = None):
        self.val = val
        self.left = left
        self.right = right
        
class solution:
    def Max_Node(self,root):
        res = []
        def inorder(root):
            if root is None:
                return 0
            inorder(root.left)
            res.append(root.val)
            inorder(root.right)
        inorder(root)
        return max(res)
        
root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)
print(solution().Max_Node(root))













