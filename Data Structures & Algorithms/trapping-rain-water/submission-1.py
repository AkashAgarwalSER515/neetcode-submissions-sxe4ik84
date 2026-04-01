class Solution:
    def trap(self, height: List[int]) -> int:
        if not height:
            return 0
        res = 0
        n = len(height)

        for i in range(n):
            lMax = rMax = height[i]
            for j in range(i):
                lMax = max(lMax, height[j])
            for j in range(i + 1, n):
                rMax = max(rMax, height[j])
            res += min(lMax, rMax) - height[i]
        return res

        