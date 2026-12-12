# Delete Alternate Characters

class Solution:
    def delAlternate (self, s):
        # code here 
        res = ""
        for i in range(len(s)):
            if i%2 == 0:
                res += s[i]
        return res
