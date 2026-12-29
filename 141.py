# All Triplets with Zero Sum

class Solution:
    def findTriplets(self, arr):
        # Your code here
        a = []
        for index in range(len(arr)):
            value = arr[index]
            a.append((value,index))
        a.sort()
        l = []
        for i in range(len(arr)-2):
            j = i+1
            k = len(arr)-1
            while j < k:
                s = a[i][0]+a[j][0]+a[k][0]
                if s == 0:
                    x = a[i][1]
                    y = a[j][1]
                    z = a[k][1]
                    triplets = [x,y,z]
                    triplets.sort()
                    l.append(triplets)
                    j += 1
                    k -= 1
                elif s < 0:
                    j += 1
                else:
                    k -= 1
        return l
                    
