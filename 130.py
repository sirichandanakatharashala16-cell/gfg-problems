# Remove Duplicates Sorted Array
class Solution:
    def removeDuplicates(self, arr: list[int]) -> list[int]:
        # code here
        arr.sort()
        left = 0
        for right in range(1,len(arr)):
            if arr[left] != arr[right]:
                left += 1
                arr[left] = arr[right]
        return arr[:left+1]
        
