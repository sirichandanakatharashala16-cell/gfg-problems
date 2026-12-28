# Two Sum - Pair with Given Sum

class Solution:
    def twoSum(self, arr: list[int], target: int) -> bool:
        # code here
        arr.sort()
        left = 0
        right = len(arr) - 1
        while left < right:
            s = arr[left] + arr[right]
            if s == target:
                return True
                left += 1
                right -= 1
            elif s > target:
                right -= 1
            else:
                left += 1
        return False
