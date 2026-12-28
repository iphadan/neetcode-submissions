class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = []
        length = len(nums)
        nums = sorted(nums)
        for i in range(length):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            left = i + 1
            right = length - 1
            while left < right:
                s = nums[i] + nums[left] + nums[right]
                if s > 0:
                    right -=1

                elif s < 0:
                    left +=1
                else:
                    if [nums[i] ,nums[left] ,nums[right]] not in result:
                        result.append([nums[i] ,nums[left] ,nums[right]])
                    left += 1
        return result


                
                
