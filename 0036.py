# Keypad Typing

class Solution:
    def printNumber(self, s):
        # code here
        res = ""
        d ={ 2 : 'abc',3 : 'def',4 : 'ghi', 5 : 'jkl', 6: 'mno',7: 'pqrs',8:'tuv',9:'wxyz'}
        for i in s:
            for key,value in d.items():
                if i in value:
                    res += str(key)
        return res
