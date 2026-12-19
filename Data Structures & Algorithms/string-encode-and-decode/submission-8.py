class Solution:

    def encode(self, strs: List[str]) -> str:
        result=""
        for i in strs:
            result += str(len(i)) + "#" + i
        return result


    def decode(self, s: str) -> List[str]:
        result = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != '#':      # find the end of the length
                j += 1
            length = int(s[i:j])    # the number before '#'
            result.append(s[j + 1 : j + 1 + length])
            i = j + 1 + length      # jump to the next length
        return result

