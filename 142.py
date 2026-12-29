# Intersection of Two Sorted Arrays

class Solution:
    def intersection(self, arr1, arr2):
        #code here
        l = []
        i = 0
        j = 0
        while i < len(arr1) and j < len(arr2):
            if arr1[i] == arr2[j]:
                l.append(arr1[i])
                i +=1
                j +=1
            elif arr1[i] < arr2[j]:
                i += 1
            else:
                j += 1
        return sorted(list(set(l)))
