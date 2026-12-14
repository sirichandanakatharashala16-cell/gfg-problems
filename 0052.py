# Remainder with 7

class Solution:
    def remainderWith7(self, num_str):
        #Code here
        rem = 0
        for ch in num_str:
            rem = (rem * 10 + int(ch)) % 7
        return rem
