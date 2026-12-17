# Delete Mid of Stack

class Solution:
    def deleteMid(self, s):
        # code here
        temp = []
        n = len(s)
        mid = n // 2
        for i in range(mid):
            temp.append(s.pop())
        s.pop()
        while temp:
            s.append(temp.pop())
