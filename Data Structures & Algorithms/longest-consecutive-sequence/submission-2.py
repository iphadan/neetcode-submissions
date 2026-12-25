class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        best = 0
        for n in nums:
            if (n - 1) not in nums:      # n is the start of a sequence
                current = n
                count = 0
                while current in nums:       # keep counting upward
                    current += 1
                    count += 1
                best = max(best, count)
        return best

    