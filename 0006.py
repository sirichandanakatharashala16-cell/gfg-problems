# Replace all 0's with 5

class Solution:
    def convertFive(self, n):
        # code here
        s = str(n)
        s = s.replace('0','5')
        num = int(s)
        return num
        
