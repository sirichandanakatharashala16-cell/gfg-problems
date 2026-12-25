# Mean or Average of Array

class Solution:
    def findMean(self, arr):
        # code here 
        s = 0
        for i in arr:
            s += i
        return s // len(arr)
