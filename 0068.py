# Quadratic Equation Roots

class Solution:
    def quadraticRoots(self, a, b, c):
        # code here
        D = b**2-4*a*c
        if D < 0:
            return [-1]
        sqt_D = math.sqrt(D)
        root1 = math.floor((-b + sqt_D)/ (2 *a))
        root2 = math.floor((-b - sqt_D) / (2 * a))
        return sorted([root1,root2],reverse=True)
