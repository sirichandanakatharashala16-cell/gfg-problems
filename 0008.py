# Minimum Distance in Array

class Solution:
    def minDist(self, arr: list[int], x: int, y: int) -> int:
        # code here
        m = float('inf')
        a = -1
        b = -1
        
        for i in range(len(arr)):
            if arr[i] == x:
                a = i
                
            if arr[i] == y:
                b = i
                
            if a != -1 and b != -1:
                m = min(m, abs(a-b))

        if m == float('inf'):
            return -1
        return m
