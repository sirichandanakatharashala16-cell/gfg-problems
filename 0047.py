# Remove Repeated Digits

class Solution:
    def modify(self, N):
        #code here
        s = str(N)
        res = [s[0]]
        for i in range(1,len(s)):
            if s[i] != s[i-1]:
                res.append(s[i])
        return "".join(res)
