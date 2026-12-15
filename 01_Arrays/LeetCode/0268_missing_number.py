class Solution:
    def missingNumber(self, nums: list[int]) -> int:
     n = len(nums)    
     expected_sum= sum(range(n+1))
     actual_sum = sum(nums)
     missing = expected_sum-actual_sum
     return missing