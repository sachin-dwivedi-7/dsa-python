class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        target = 0

        for i in nums:
            target = target ^ i

        return target