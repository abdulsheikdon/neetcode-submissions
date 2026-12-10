class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        nums = sorted(set(nums))
        length = 1
        best = 1

        for i in range(1, len(nums)):
            if nums[i] == nums[i - 1] + 1:
                length += 1
                best = max(best, length)
            else:
                length = 1
        return best