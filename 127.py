
# Count Sum Pairs in Sorted
class Solution:
    def countPairs(self, arr, target): 
        #  Code Here
        left = 0
        right = len(arr)-1
        count = 0
        while left <= right:
            s = arr[left] + arr[right]
            if s < target:
                left += 1
            elif s > target:
                right -= 1
            else:
                if arr[left] == arr[right]:
                    count += (right-left) * (right-left + 1)// 2
                    break
                left_val = arr[left]
                right_val = arr[right]
                left_count = 0
                right_count = 0
                while left <= right and arr[left] == left_val:
                    left_count += 1
                    left += 1
                while left <= right and arr[right] == right_val:
                    right_count += 1
                    right -= 1
                count += left_count * right_count
        return count
