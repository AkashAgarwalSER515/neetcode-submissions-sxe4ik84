class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        prevMap = {i : [] for i in range(numCourses)}
        visited = set()

        for crs, prev in prerequisites:
            prevMap[crs].append(prev)


        def dfs(crs):
            if crs in visited:
                return False

            if prevMap[crs] == []:
                return True
            
            visited.add(crs)
            for pre in prevMap[crs]:
                if not dfs(pre):
                    return False
            visited.remove(crs)
            return True

        for crs in range(numCourses):
            if not dfs(crs):
                return False
        return True