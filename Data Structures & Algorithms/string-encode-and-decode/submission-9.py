class Solution:

    def encode(self, strs: List[str]) -> str:
        result=""
        for i in strs:
            result += str(len(i)) + "#" + i
        return result


    def decode(self,s: str) -> List[str]:
        result= []
        length = ""
        i=0
        while i < len(s):
            if s[i] == '#':
                string = ""

                if length != "":                
                    for j in range(i+1, i + int(length) + 1):
                        if i + int(length) + 1 > len(s):
                            break
                        string += s[j]
                        
                    i = i + int(length)
                    result.append(string)
                    length=""
              

            elif s[i] in ['0','1','2','3','4','5','6','7','8','9']:
                length += s[i]
            i+=1


        return result

