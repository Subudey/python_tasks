class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        n = len(nums)
        nums = set(nums)
        result = [num for num in range(1, n + 1) if num not in nums]

        return result