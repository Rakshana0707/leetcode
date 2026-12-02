class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        map={}
        for i in range(0, len(nums)):
            val=target-nums[i]
            if val in map:
                return i, map[val]
            else:
               map[nums[i]]=i