# Segregate Different Types of Characters

class Solution:
    def splitString(self, s): 
        # code here 
        l = []
        digits = []
        specials = []
        for ch in s:
            if ch.isalpha():
                l.append(ch)
            elif ch.isdigit():
                digits.append(ch)
            else:
                specials.append(ch)
        if l:
            s1 = "".join(l)
        else:
            s1 = "-1"
        if digits:
            s2 = "".join(digits)
        else:
            s2 = "-1"
        if specials:
            s3 = "".join(specials)
        else:
            s3 = "-1"
        return [s1,s2,s3]
