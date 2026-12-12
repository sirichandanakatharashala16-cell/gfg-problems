# Check Palindrome Ignoring Case

class Solution:
    def isPalindrome(self, s: str) -> bool:
        # code here
        return s.lower() == s[::-1].lower()
