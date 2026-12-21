# BFS of Graph

class Solution:
    def bfs(self, adj: list[list[int]]) -> list[int]:
        # code here
        visited = [False] * len(adj)
        queue = []
        result = []
        
        queue.append(0)
        visited[0] = True
        while queue:
            node = queue.pop(0)
            result.append(node)
            for neighbor in adj[node]:
                if not visited[neighbor]:
                    visited[neighbor] = True
                    queue.append(neighbor)
        return result
