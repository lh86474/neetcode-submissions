class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        if len(s) == 1:
            return 1
        count = {}
        left = 0
        right = 1
        answer = 1
        count[s[left]] = 1
        while right != len(s):
            if s[right] in count:
                count[s[right]] += 1
            else:
                count[s[right]] = 1
            windowSize = (right - left) + 1
            replacements = windowSize - max(count.values())
            if replacements > k:
                while replacements > k:
                    count[s[left]] -= 1
                    left += 1
                    windowSize = right - left + 1
                    replacements = windowSize - max(count.values())
            right += 1
            answer = max(answer, windowSize)
        return answer