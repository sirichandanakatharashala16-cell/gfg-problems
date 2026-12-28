# Floor and Ceil in Unsorted

class Solution:
    def getFloorAndCeil(self, x: int, arr: list) -> list:
        # code here
        floor = -1
        ceil = -1
        for i in range(len(arr)):
            if arr[i] <= x and (floor == -1 or arr[i] > floor):
                floor = arr[i]
            if arr[i] >= x and (ceil == -1 or arr[i] < ceil):
                ceil = arr[i]
        return [floor,ceil]
