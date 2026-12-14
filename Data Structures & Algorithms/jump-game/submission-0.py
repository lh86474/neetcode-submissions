class Solution:
    def canJump(self, nums: List[int]) -> bool:
        maxReach = 0
        currentIndex = 0
        for i in range(0, len(nums), 1):
            if i > maxReach:
                return False
            maxReach = max(maxReach, nums[i] + i)
        return True