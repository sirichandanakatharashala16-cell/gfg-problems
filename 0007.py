# Count Smaller in Array
class Solution:
    def countOfElements(self, x, arr):
        # code here
        arr.sort()
        l = []
        for i in arr:
            if i <= x:
                l.append(i)
        return len(l)
