class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        nodes = 0
        visited = set()
        path = defaultdict(list)
        for u, v in edges:
            path[u].append(v)
            path[v].append(u)
        
        def dfs(i, prev):
            if i in visited:
                return False
            visited.add(i)
            for j in path[i]:
                if j == prev:
                    continue
                if not dfs(j, i):
                    return False
            return True
        return dfs(0, -1) and n == len(visited)