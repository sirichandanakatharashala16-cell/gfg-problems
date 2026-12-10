# Array with All Palindromes

class Solution:
    def isPalinArray(self, arr):
         # code here
        l = []
        for i in arr:
            temp = i
            rev = 0
             
            while temp > 0:
                digit = temp % 10
                rev = rev * 10 + digit
                temp = temp // 10
                
            if i == rev:
                l.append(i)
                
        if arr == l:
            return True
        return False
        
                 
        
             
