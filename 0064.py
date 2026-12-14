# Successful Penalty Conversions

class Solution:
    def countCoversions(self, s):
        # code here
        count = 0
        for i in range(len(s)-1):
            if s[i] == '2' and s[i+1]== '1':
                count += 1
        return count
