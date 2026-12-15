# Median of Array

class Solution:
    def findMedian(self, arr):
        #code here.
        arr.sort()
        n = len(arr)
        mid = n // 2
        if n % 2 != 0:
            return arr[mid]
        return (arr[mid-1] + arr[mid]) / 2
