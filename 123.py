# House Robber

class Solution:
    def maximizeMoney(self, n: int, k: int) -> int:
        # code here
        m = 0
        s = 0
        for i in range(n):
            if i % 2 == 0:
                s += k
        return max(m,s)
