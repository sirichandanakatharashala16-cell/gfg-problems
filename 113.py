# Directed Graph Cycle

from collections import deque

class Solution:
    def isCyclic(self, adj: list[list[int]]) -> bool:
        # code here
        V = len(adj)
        indegree = [0] * V
        # 1. Calculate in-degree of every node
        for u in range(V):
            for v in adj[u]:
                indegree[v] += 1
                
        queue = deque()
        for i in range(V):
            if indegree[i] == 0:
                queue.append(i)
        count = 0
        while queue:
            node = queue.popleft()
            count += 1
            
            for v in adj[node]:
                indegree[v] -= 1
                if indegree[v] == 0:
                    queue.append(v)
        return count != V
