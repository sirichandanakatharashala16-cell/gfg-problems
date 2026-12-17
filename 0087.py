# Previous Greater Element

class Solution:
	def preGreaterEle(self, arr):
		# code here
		stack = []
		greater = {}
		for i in range(len(arr)):
		    while stack and stack[-1] <= arr[i]:
		        stack.pop()
		    if stack:
		        greater[i] = stack[-1]
		    else:
		        greater[i] = -1
		    stack.append(arr[i])
		ans = []
		for i in range(len(arr)):
		    ans.append(greater[i])
		return ans
		        
