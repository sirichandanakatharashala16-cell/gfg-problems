# 3Sum Closest

class Solution:
    def closest3Sum(self, arr, target):
        # code here
        arr.sort()
        closest = arr[0]+arr[1]+arr[2]
        for i in range(len(arr)-2):
            left = i+1
            right = len(arr)-1
            while left < right:
                total = arr[i]+arr[left]+arr[right]
                if abs(total-target) < abs(closest-target):
                    closest = total
                elif abs(total-target) == abs(closest-target):
                    closest = max(closest,total)
                if total < target:
                    left += 1
                elif total > target:
                    right -= 1
                else:
                    return total
        return closest
                    
