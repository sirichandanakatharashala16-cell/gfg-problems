#Reverse Array Using Stack

class Solution:
    def reverseArray(self, arr):
        # code here
        while arr:
            x = arr.pop()
            print(x,end=" ")
