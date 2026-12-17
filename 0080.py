# Pairwise Consecutive Elements

class Solution:
    def pairWiseConsecutive(self, st: list[int]) -> bool:
        # code here
        n = len(st)
        if n<= 1:
            return True
        if n % 2 == 1:
            start = n-2
        else:
            start = n-1
        for i in range(start,0,-2):
            if abs(st[i]-st[i-1]) != 1:
                return False
        return True
                
        
        
