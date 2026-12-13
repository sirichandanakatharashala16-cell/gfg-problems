# Length of the Last Word

class Solution:
    def lastWordLen(self, s):
        # code here
        l = []
        a = s.split()
        l.append(a)
        return len(a[-1])
