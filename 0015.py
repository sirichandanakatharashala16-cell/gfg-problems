# Palindrome Array

class Solution:
    def isPalindrome(self, arr):
        # code here
        return arr == arr[::-1]
