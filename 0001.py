# Check Consonants and Vowels

class Solution:
    def checkString(self, s: str) -> int:
        # code here
        count_v = 0
        count_c = 0
        vowels ='aeiou'
        for i in s:
            if i in vowels:
                count_v += 1
            else:
                count_c += 1
        if count_v == count_c:
            return 0
        elif count_v > count_c:
            return 1
        else:
            return -1
    
