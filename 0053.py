# Odd to Largest Even with One Swap

class Solution:
    def makeEven(self, s):
        # code here
        l = list(s)
        n = len(l)
        last_digit = l[-1]
        swap_idx = -1
        for i in range(n-1):
            if int(l[i])% 2 == 0:
                if l[i] < last_digit:
                    swap_idx = i
                    break
                swap_idx = i
        if swap_idx != -1:
            l[swap_idx],l[-1]=l[-1],l[swap_idx]
        return "".join(l)
