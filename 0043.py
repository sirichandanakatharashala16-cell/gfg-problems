# Remove All Except Alphabets

class Solution:
    def removeChars(self, s: str) -> str:
        # code here
        res = ''
        for i in s:
            if i.isalpha():
                res += i
        return res
