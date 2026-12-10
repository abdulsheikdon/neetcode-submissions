class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        nums = set(nums)
        best = 0

        for num in nums:
            if num - 1 not in nums:
                next_num = num + 1
                length = 1
                while next_num in nums:
                    next_num += 1
                    length += 1
                best = max(best, length)
        return best