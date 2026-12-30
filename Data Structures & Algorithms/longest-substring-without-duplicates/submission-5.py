class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        right = 1
        result = 0
        while True:
            if len(s) <= 1:
                return len(s)
            if left > len(s) or right >= len(s):
                break
            if s[right] not in s[left:right]:
                right +=1
                result = max(result,right-left)    
            else:
                result = max(result,right-left)
                left +=1
            
        return result 
            
            
        