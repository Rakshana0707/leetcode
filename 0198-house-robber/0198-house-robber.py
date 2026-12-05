class Solution:
    def rob(self, nums: list[int]) -> int:
        bag1 = 0
        bag2 = 0
        for i in range(0, len(nums)):
            rob=max(bag2, bag1+nums[i])
            bag1 = bag2
            bag2 = rob
        return bag2