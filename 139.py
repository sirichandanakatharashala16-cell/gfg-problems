# Matrix Traversal


class Solution:
    def twoDimensional(self, mat: list[list[int]]) -> None:
        # code here
        for row in mat:
            for val in row:
                print(val,end=" ")
            print()
