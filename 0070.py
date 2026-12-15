# Sum of Natural Number Cubes

class Solution:
    def sumOfSeries(self, n: int) -> int:
        #code here
        s = 0
        for i in range(n+1):
            s += i**3
        return s
