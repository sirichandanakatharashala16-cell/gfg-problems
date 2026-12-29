# Array fill

class Solution:
    def fillArray(self, arr: list[int], k: int) -> None:
        # code here
        for i in range(len(arr)):
            arr[i] = k
