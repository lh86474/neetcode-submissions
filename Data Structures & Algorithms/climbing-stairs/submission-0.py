class Solution:
    def climbStairs(self, n: int) -> int:
        # memoize, use 1D to store 
        M = [1, 1, 2]
        for i in range(3, n + 1):
            M.append(M[i-1] + M[i-2])
        return M[n]