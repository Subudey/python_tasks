class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        nums = set(nums)
        longest = 0

        for num in nums:
            if (num - 1) not in nums:
                streak = 1

                while (num + streak) in nums:
                    streak += 1

                longest = max(longest, streak)

        return longest