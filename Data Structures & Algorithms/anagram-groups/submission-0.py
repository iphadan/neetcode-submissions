class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_dic = {}
        for word in strs:
            sorted_wd = ''.join(sorted(word))
            if sorted_wd in anagram_dic.keys():
                anagram_dic[sorted_wd].append(word)
            else:
                anagram_dic[sorted_wd] = [word]
        return list(anagram_dic.values())
