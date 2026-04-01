class Solution:
    def hammingWeight(self, n: int) -> int:
        res = 0
        while n:
            count = 1
            # res += n % 2
            # n = n >> 1
            n &= (n-1)
            res += 1
        return res
        