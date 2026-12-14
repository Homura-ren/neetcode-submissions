class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        preMap = { i: [] for i in range(numCourses)}
        visitetPath = set()

        for crs, pre in prerequisites:
            preMap[crs].append(pre)
        
        def dfs(crs):
            if crs in visitetPath:
                return False
            if preMap[crs] == []:
                return True
            
            visitetPath.add(crs)
            for p in preMap[crs]:
                if not dfs(p):
                    return False
            visitetPath.remove(crs)
            preMap[crs] = []
            return True
        
        for crs in range(numCourses):
            if not dfs(crs):
                return False
        return True








