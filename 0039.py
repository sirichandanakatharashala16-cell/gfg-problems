# String with Number at End

class Solution:
	def isSame(self, s):
		# code here
		i = len(s) - 1
        while i >= 0 and s[i].isdigit():
            i -= 1
        num = s[i + 1 :]
        if not num:
            return "0"
        if i+ 1 == int(num):
            return '1'
        else:
            return '0'
