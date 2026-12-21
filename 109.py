# Path Exists Between Two Vertices


class Solution:
    def checkPath(self, adj: list[list[int]], u: int, v: int) -> bool:
        # code here
        if u == v:
            return True
        visited = {u}
        stack = [u]
        while stack:
            node = stack.pop()
            if node == v:
                return True
            for neighbor in adj[node]:
                if neighbor not in visited:
                    visited.add(node)
                    stack.append(neighbor)
        return False
