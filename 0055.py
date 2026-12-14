# Power Using Recursion

class Solution:
    def recursivePower(self, n: int, p: int) -> int:
        # code here
        if p == 0:
            return 1
        return n * self.recursivePower(n,p-1)
