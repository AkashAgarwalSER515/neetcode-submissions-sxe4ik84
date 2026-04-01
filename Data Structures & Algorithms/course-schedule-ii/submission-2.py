class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        prevMap = {i: [] for i in range(numCourses)}
        visited = set()
        cycle = set()
        res = []

        for crs, preq in prerequisites:
            prevMap[crs].append(preq)

        def dfs(crs):
            if crs in cycle:
                return False
            if crs in visited:
                return True



            cycle.add(crs)
            for pre in prevMap[crs]:
                if not dfs(pre):
                    return False
            cycle.remove(crs)
            visited.add(crs)
            res.append(crs)

            return True

        
        for crs in range(numCourses):
            if not dfs(crs):
                return []
        return res
