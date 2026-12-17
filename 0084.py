# Next Smaller Element


class Solution:
	def nextSmallerEle(self, arr):
		# code here
		stack = []
		d = {}
		for i in range(len(arr)):
		    while stack and arr[i]<arr[stack[-1]]:
		        t = stack.pop()
		        d[t] = arr[i]
		    stack.append(i)
		while stack:
		    t = stack.pop()
		    d[t] = -1
        res = []
        for i in range(len(arr)):
            res.append(d[i])
        return res


