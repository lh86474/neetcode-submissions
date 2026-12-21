class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0;
        num_set = set(nums)
        maxLength = 0 
        # iterate through the set
        currentLength = 0
        for num in num_set:
            # skip
            if num - 1 in num_set:
                continue
            # start streak
            currentLength = 1
            while num + currentLength in num_set:
                currentLength += 1
            maxLength = max(currentLength, maxLength)
        return maxLength

