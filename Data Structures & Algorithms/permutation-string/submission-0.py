class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        answer = False
        if (len(s2) < len(s1)):
            return False
        map1 = {}
        map2 = {}
        for char in s1:
            if char not in map1:
                map1[char] = 1
            else:
                map1[char] += 1
        left = 0

        for right in range(len(s2)):
            if s2[right] not in map2:
                map2[s2[right]] = 1
            else:
                map2[s2[right]] += 1
            if right - left + 1 > len(s1):
                map2[s2[left]] -= 1
                if map2[s2[left]] == 0:
                    del map2[s2[left]]
                left += 1
            if map2 == map1:
                answer = True
        return answer            
