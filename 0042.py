# Red OR Green

class Solution:
    def redOrGreen(self, s: str) -> int:
        # code here
        r = s.count('R')
        g = s.count('G')
        return min(r,g)
