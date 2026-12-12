# Alternate Merge Two Strings

class Solution:
    def merge(self, s1, s2):
        # code here
        res = []
        n1,n2 = len(s1),len(s2)
        i = j = 0
        while i < n1 and j < n2:
            res.append(s1[i])
            res.append(s2[i])
            i += 1
            j += 1
        
        if i <n1:
            res.append(s1[i:])
        if j < n2:
            res.append(s2[j:])
        return "".join(res)
