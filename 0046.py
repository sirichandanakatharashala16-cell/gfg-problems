# Array Product Even or Odd

class Solution:
    def isProductEven(self, arr: list[int]) -> bool:
        # code here 

        for i in arr:
            if i % 2 == 0:
                return True
        return False
