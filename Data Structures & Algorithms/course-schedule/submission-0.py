class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        path = set()
        for r in prerequisites:
            for c in r:
                if c in path:
                    return False
                else:
                    path.add(c)
            path.pop()
        return True