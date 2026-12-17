class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        kvc = {}
        kvc2 = {}
        for c in s:
            if c in kvc.keys():
                kvc[c] += 1
            else:
                kvc[c] = 1
        for c in t:
            if c in kvc2.keys():
                kvc2[c] += 1
            else:
                kvc2[c] = 1
        for key,value in kvc.items():
            if key in kvc2.keys():
                if kvc2[key] != value:
                    return False
            else:
                return False
        return True

        
    

