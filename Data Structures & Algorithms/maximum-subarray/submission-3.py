# Greedy solution
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        result = nums[0]
        currentSum = 0
        for i in nums:
            currentSum += i
            if currentSum > result:
                result = currentSum
            if currentSum < 0:
                currentSum = 0
                continue
        return result
             