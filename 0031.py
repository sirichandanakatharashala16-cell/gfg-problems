# First Letter of Every Word

class Solution:
	def firstAlphabet(self, s):
		# code here
		res = ""
		res += s[0]
		for i in range(len(s)):
		    if s[i] == " ":
		        res += s[i+1]
		return res 
