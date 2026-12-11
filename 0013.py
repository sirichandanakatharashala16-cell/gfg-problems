# Sum Except First and Last

class Solution:
    def sumExceptFirstLast(self,arr):
        # code here
        return sum(arr[1:len(arr)-1])
