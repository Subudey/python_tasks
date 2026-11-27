class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        result = []
        cnt_dict = {}

        for num in nums1:
            cnt_dict[num] = cnt_dict.get(num, 0) + 1

        for num in nums2:
            if num in cnt_dict and cnt_dict[num] > 0:
                result.append(num)
                cnt_dict[num] -= 1

        return result