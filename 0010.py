# Count Odd and Even

class Solution:
	def countOddEven(self, arr):
	    even_c = 0
		odd_c = 0
		for i in arr:
		    if i %2 != 0:
		       odd_c += 1
		    else:
		        even_c += 1
		return odd_c,even_c
		  
		  
		        
