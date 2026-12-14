# Count Digits in Number

class Solution:
    def countDigits(self, n: int) -> int:
        # Code here
        if n == 0:
            return 1 
        if n < 10:
            return 1
        return 1 + self.countDigits(n//10)
