# Pair With Difference

class Solution:
    def findPair(self, arr: list[int], x: int) -> int:
        # code here
        arr.sort()
        left = 0
        right = 1
        while left < len(arr) and right < len(arr):
            if left != right:
                diff = arr[right] - arr[left]
                if diff == x:
                    return True
                elif diff < x:
                    right += 1
                else:
                    left += 1
            else:
                right += 1
        return False
