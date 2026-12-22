# Degree For Each Vertex

class Solution:
    def findInOutDegree(self, V: int, edges: list[list[int]]) -> list[list[int]]:
        # code here
        res = [[0,0] for _ in range(V)]
        for u,v in edges:
            res[u][1] += 1
            res[v][0] += 1
        return res
