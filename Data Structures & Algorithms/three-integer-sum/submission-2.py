class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        solution = []
        nums.sort()
        l = 0
        for i in range(0, len(nums)):
            l = i
            k = i + 1
            r = len(nums) - 1
            while k < r:
                if (nums[l] + nums[k] +nums[r] > 0):
                    r -= 1
                elif (nums[l] +nums[k] +nums[r] < 0):
                    k += 1
                else:
                    insertion = [nums[l],nums[k],nums[r]]
                    insertion.sort()
                    if insertion not in solution:
                        solution.append(insertion)
                    k += 1
                    r -= 1 
        return solution

