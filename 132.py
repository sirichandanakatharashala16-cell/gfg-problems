# Decrement Array Values by 1

class Solution:
    def decrementArray(self, arr: list[int], n: int) -> list[int]:
        # code here
        l = []
        for i in arr:
            res = i - 1
            l.append(res)
        return l
