class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        temp_dic = {}
        for i in nums:
            if i in temp_dic.keys():
                temp_dic[i] += 1
            else:
                temp_dic[i] = 1
        result =[]
   
        for i in range(0,k):
            max_val = -1001
            max_count = 0
            for key,value in temp_dic.items():
                if value > max_count:
                    max_count = value
                    max_val = key
            temp_dic[max_val] = -1001
            result.append(max_val)
            

        return result

        