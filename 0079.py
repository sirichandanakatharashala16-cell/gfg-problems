# Array to Stack

class Solution:
    
    #  Push elements of an array into a stack.
    def push(self, arr):
        # code here
        stack = []
        for num in arr:
            stack.append(num)
        return stack
    
    #  Print elements of a stack and pop them.
    def printAndPop(self, stack):
        # code here
        while stack:
            print(stack.pop(),end=" ")
