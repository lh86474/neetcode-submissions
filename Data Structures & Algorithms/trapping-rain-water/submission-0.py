class Solution:
    def trap(self, height: List[int]) -> int:
        solution = 0
        if not height:
            return 0
        l = 0
        r = len(height) - 1
        left_max = height[l]
        right_max = height[r]
        while l < r:
            if left_max < right_max:
                l += 1
                left_max = max(left_max, height[l])
                solution += left_max - height[l]
            else:
                r -= 1
                right_max = max(right_max, height[r])
                solution += right_max - height[r]
        return solution
