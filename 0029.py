# Reverse Vowels

class Solution:
    def modify(self, s):
        # code here
        vowels = "aeiou"
        res = ''
        for ch in s:
            if ch in vowels:
                res += ch
        ans = ""
        idx = len(res) -1
        for ch in s:
            if ch in vowels:
                ans += res[idx]
                idx -= 1
            else:
                ans += ch
        return ans
            
