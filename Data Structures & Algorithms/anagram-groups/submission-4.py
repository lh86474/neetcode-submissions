class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        map = {}
        for s in strs:
            key = [0] * 26
            for i in range(0, len(s)):
                character = s[i:i+1]
                index = ord(character.lower()) - ord('a')
                key[index] += 1
            mapKey = tuple(key)
            if map.get(mapKey) == None:
                map[mapKey] = [s]
            else:
                map[mapKey].append(s)
        return list(map.values())
        
            
                