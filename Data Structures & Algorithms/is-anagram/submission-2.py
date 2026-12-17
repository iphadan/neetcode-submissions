class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        kvc = {}
        kvc2 = {}
        for i in range(0,len(s)):
            if s[i] in kvc.keys():
                kvc[s[i]] += 1
            else:
                kvc[s[i]] = 1
            if t[i] in kvc2.keys():
                kvc2[t[i]] += 1
            else:
                kvc2[t[i]] = 1
        for key,value in kvc.items():
            if key in kvc2.keys():
                if kvc2[key] != value:
                    return False
            else:
                return False
        return True

        
    

