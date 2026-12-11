# Adjacent XOR Transformation

class Solution:
    def xorArray(self, arr):
        # code here
        n = len(arr)
        for i in range(0,n-1):
            arr[i] = arr[i] ^ arr[i+1]
        return arr
