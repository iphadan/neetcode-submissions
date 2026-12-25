class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        left = -1
        right = 0
        result = True
        while abs(left) +  right < len(s):
            if not s[left].isalnum():
                left -= 1
                continue
            if not s[right].isalnum():
                right += 1
                continue
            if s[right] != s[left]:
                result = False
                break
            left -=1
            right += 1
            
        return result