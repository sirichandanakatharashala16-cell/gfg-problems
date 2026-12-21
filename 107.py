# DFS of Graph

class Solution:
    def dfs(self, adj: list[list[int]]) -> list[int]:
        # code here
        visited = [False] * len(adj)
        result = []
        def dfs_graph(Node):
            visited[Node] = True
            result.append(Node)
            for neighbour in adj[Node]:
                if not visited[neighbour]:
                    dfs_graph(neighbour)
        dfs_graph(0)
        return result
            
