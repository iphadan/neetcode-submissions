class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        difference_dic = {}
        for i in range(0,len(nums)):
            difference = target - nums[i]
            if nums[i] in difference_dic.keys():
                 return [difference_dic[nums[i]], i]
            else:
                difference_dic[difference] = i
        return []
        