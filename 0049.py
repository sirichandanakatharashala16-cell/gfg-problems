# Remove Characters from Alphanumeric String

class Solution:
	def removeCharacters(self, s):
		# code here
		res = ""
		for ch in s:
		    if ch.isnumeric():
		        res += ch
		return res
