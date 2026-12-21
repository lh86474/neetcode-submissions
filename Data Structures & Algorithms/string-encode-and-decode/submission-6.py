class Solution:

    def encode(self, strs: List[str]) -> str:
        encodedString = ""
        for s in strs:
            encoded = f"{len(s)}l{s}"
            encodedString += encoded
        return encodedString

    def decode(self, s: str) -> List[str]:
        decodedList = []
        i = 0
        while i < len(s):
            p = i
            while s[p] != "l":
                p += 1
            length = int(s[i:p])
            e = p + 1
            decodedStr = s[e: e + length]
            decodedList.append(decodedStr)
            i = length + e
        return decodedList
                 