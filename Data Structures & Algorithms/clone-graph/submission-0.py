"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        q = deque()
        visited = {}
        def bfs(curr):
            q.append(node.neighbors)
            while q:
                neighbors=q.pop().neighbors
                for neighbor in neighbors:
                    if not visited:
                        clone=Node(neighbor.val)
                        visited[curr].neighbors.append(visited[neighbor])
                        
                        visited[curr]=neighbor
        bfs(node)
        return curr


