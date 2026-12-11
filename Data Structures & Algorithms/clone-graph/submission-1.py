"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return []
        q = deque()
        visited = {}
        def bfs(curr):
            q.append(node)
            while q:
                neighbors=q.popleft().neighbors
                for neighbor in neighbors:
                    if neighbor not in visited:
                        clone=Node(neighbor.val)
                        visited[neighbor]=clone
                        visited[curr].neighbors.append(visited[neighbor])
                    q.append(neighbor)
                        
        bfs(node)
        return visited[node]


