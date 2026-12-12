# Remove Vowels

class Solution:
    def removeVowels(self, s):
        # code here
        vowels = "aeiou"
        res = ""
        for i in s:
            if i not in vowels:
                res += i
        return res
