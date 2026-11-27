class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:

        k = 1

        for index in range(1, len(nums)):
            if nums[index] != nums[index - 1]:
                nums[k] = nums[index]
                k += 1

        return k