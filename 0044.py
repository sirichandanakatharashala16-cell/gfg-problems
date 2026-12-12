# Front-Back Transformation of String

class Solution:
    def transformString(self, s):
        # code here
        result = []
        for ch in s:
            if 'a' <= ch <= 'z':
                result.append(chr(ord('z')-(ord(ch)-ord('a'))))
            elif 'A' <= ch <= 'Z':
                result.append(chr(ord('Z') - (ord(ch) - ord('A'))))
        return "".join(result)
