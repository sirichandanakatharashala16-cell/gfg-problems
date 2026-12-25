# Absolute Value

class Solution:
    def isDigitSumPalindrome(self, n):
        #code here
        l = []
        while n > 0:
            digit = n % 10
            l.append(digit)
            n = n // 10
        ans = sum(l)
        s = str(ans)
        return s == s[::-1]
