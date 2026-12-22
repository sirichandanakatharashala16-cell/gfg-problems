# Topological Sort


class Solution:
    def topoSort(self, adj: list[list[int]]) -> list[int]:
        # code here
        V = len(adj)
        queue = []
        indegree = [0] * V
        # 1. Calculate in-degree of every node
        for u in range(V):
            for v in adj[u]:
                indegree[v] += 1
        # 2. Add all nodes with in-degree 0 to the queue
        for i in range(V):
            if indegree[i] == 0:
                queue.append(i)
        # 3. BFS to build the topological order.
        res = []
        while queue:
            u = queue.pop(0)
            res.append(u)
            for v in adj[u]:
                indegree[v] -= 1
                if indegree[v] == 0:
                    queue.append(v)
        return res
                
