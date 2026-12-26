# Reverse Sum Palindrome

class Solution:
    def isSumPalindrome (self, n):
        # code here
        for _ in range(6):
            s = str(n)
            if s == s[::-1]:
                return n
            rev = int(s[::-1])
            n = n + rev
        return -1
