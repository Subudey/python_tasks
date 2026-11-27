class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:

        fast = 0
        slow = 0

        while fast < len(nums) and slow < len(nums):
            if nums[fast] != val:
                temp = nums[fast]
                nums[fast] = nums[slow]
                nums[slow] = temp

                slow += 1

            fast += 1

        return slow