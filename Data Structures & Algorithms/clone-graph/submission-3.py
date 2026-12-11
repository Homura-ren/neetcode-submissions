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
            return None
        q = deque()
        visited = {}
        def bfs(node):
            q.append(node)
            while q:
                curr=q.popleft()
                neighbors=curr.neighbors
                visited[node]=Node(node.val)
                for neighbor in neighbors:
                    if neighbor not in visited:
                        visited[neighbor]=Node(neighbor.val)
                        q.append(neighbor)
                    visited[curr].neighbors.append(visited[neighbor])
        bfs(node)
        return visited[node]


