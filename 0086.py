# Reverse Using Stack


class Solution:
    def reverse(self, s: str) -> str:
        #code here 
        stack =[]
        rev = []
        for ch in s:
            stack.append(ch)
        while stack:
            rev.append(stack.pop())
        return "".join(rev)
