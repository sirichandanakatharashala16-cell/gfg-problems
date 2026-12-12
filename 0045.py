# Sort String in Descending Order

class Solution:
    def reverseSort(self, s): 
        # code here
        new_s = sorted(s)
        new_s1 = new_s[::-1]
        return "".join(new_s1)
