# Missing in Array

class Solution:
    def missingNum(self, arr: list[int]) -> int:
        # code here
        n = len(arr)+1
        total = n * (n + 1) // 2
        actual = 0
        for i in arr:
            actual += i
        return total - actual
