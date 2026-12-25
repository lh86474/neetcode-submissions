class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        distinct = set()
        start = 0
        solution = 0
        localSolution = 0
        for i in range(0, len(s)):
            if s[i] not in distinct:
                distinct.add(s[i])
                localSolution += 1
            else:
                while s[i] in distinct:
                    distinct.remove(s[start])
                    start += 1
                    localSolution -= 1
                distinct.add(s[i])
                localSolution += 1
            solution = max(localSolution, solution)
        return solution