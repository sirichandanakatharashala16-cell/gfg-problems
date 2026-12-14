# Divisibility by 4 Check

class Solution:
	def divisibleBy4 (self, s):
		# code here
		last_two = s[-2:]
		ans = int(last_two)% 4
		return ans == 0
