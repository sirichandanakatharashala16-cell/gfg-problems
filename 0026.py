# Remove Common and Concat

class Solution:
    def concatenatedString(self,s1,s2):
        #code here
        s1_chars = set(s1)
        s2_chars = set(s2)
        res = ""
        for ch in s1:
            if ch not in s2_chars:
                res += ch
        for ch in s2:
            if ch not in s1_chars:
                res += ch
        if res == "":
            return -1
        return res
