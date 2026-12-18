class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        frequency = {}

        for i in nums:
            frequency[i] = frequency.get(i, 0) + 1

            if frequency[i] > len(nums) // 2:
                return i
            