# Longest Word


class Solution:
    def longest(self, arr):
        # code here
        res = arr[0]
        for word in arr:
            if len(word) > len(res):
                res = word
        return res
