# Most Frequent of Two

class Solution:
    def moreFrequent(self, arr, x, y):
        #code here
        x_f = 0
        y_f = 0
        m = 0
        for i in arr:
            if i == x:
                x_f += 1
            if i == y:
                y_f += 1
        if x_f > y_f:
            return x
        elif y_f > x_f:
            return y
        else:
            return min(x,y)
