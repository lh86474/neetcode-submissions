class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        solution = [1] * len(nums)
        currentProduct = nums[0]
        # forward traversal
        for i in range(1, len(nums)):
            solution[i] = currentProduct
            currentProduct *= nums[i]
        # backwards traversal and last element is done already
        currentProduct = nums[len(nums) - 1]
        for j in range(len(nums) - 2, -1, -1):
            solution[j] *= currentProduct
            currentProduct *= nums[j]
        return solution
        