# Smaller and Larger in Sorted

class Solution:
    def getMoreAndLess(self, arr, target):
        # code here
        min_count = 0
        max_count = 0
        for i in arr:
            if target >= i:
                min_count += 1
            if i >= target:
                max_count += 1
        return min_count,max_count
                
            
