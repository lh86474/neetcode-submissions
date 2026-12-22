class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights) - 1
        maxSolution = 0
        while l < r:
            width = r - l
            containerHeight = min(heights[l], heights[r])
            candidateSolution = width * containerHeight
            if candidateSolution > maxSolution:
                maxSolution = candidateSolution
            if heights[l] > heights[r]:
                r -= 1
            elif heights[l] < heights[r]:
                l += 1
            else:
                l += 1
        return maxSolution