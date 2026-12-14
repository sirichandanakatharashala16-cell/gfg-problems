# Decreasing Increasing Pattern

class Solution:
    def pattern(self, n: int) -> list:
        # code here
        res = []
        return self.recursion(n,res)
    
    def recursion(self,n,res):
        if n <= 0:
            res.append(n)
            return res
        res.append(n)
        self.recursion(n-5,res)
        res.append(n)
        return res
