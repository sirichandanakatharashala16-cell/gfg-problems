# Even Positioned Characters in a String

class Solution:
    def getEvenCharacters(self, s: str) -> str:
        # code here
        string = ""
        for i in range(len(s)):
            if i % 2== 0:
                string += s[i]
        return string
