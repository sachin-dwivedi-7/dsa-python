class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
     total = 0
     for i in range(len(nums)):
        for j in range(i+1,len(nums)):
            total = nums[i]+nums[j]
            if target == total :
             return [i,j]
