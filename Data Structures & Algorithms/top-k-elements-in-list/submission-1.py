class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        map = {}
        numbers = [[] for _ in range(len(nums) + 1)]
        solution = []
        # Build the frequency dict
        for num in nums:
            if map.get(num) == None:
                map[num] = 1
            else:
                map[num] += 1

        # get the value
        for num, freq in map.items():
            numbers[freq].append(num)
        # get the k most frequent numbers 
        for i in range(len(numbers) -1, 0, -1):
            for num in numbers[i]:
                solution.append(num)
            if (len(solution) == k):
                return solution
        
