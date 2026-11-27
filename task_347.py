class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        frequent_dict = {}
        counts = []

        for num in nums:
            frequent_dict[num] = frequent_dict.get(num, 0) + 1

        for num, cnt in frequent_dict.items():
            counts.append([cnt, num])

        counts.sort(reverse=True)

        return [counts[i][1] for i in range(k)]