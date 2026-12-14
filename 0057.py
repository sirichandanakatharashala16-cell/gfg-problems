# 1 to n Without Loop

class Solution:
    def printTillN(self, n):
    	#code here 
    	if n == 0:
    	    return 0
    	self.printTillN(n-1)
    	print(n,end=" ")
