Direct Edge Between Two Vertices

class Solution:
    def checkEdge(self, adj, u, v):
        for neighbor in adj[u]:
            if neighbor == v:
                return True
        return False
    
