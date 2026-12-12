# Check if All Characters Same

class Solution:
    def allCharactersSame (self, s):
        # code here
        for i in range(1,len(s)):
            if s[i] != s[0]:
                return False
        return True
