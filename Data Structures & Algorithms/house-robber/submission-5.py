class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]

        robbed = [0] * n
        robbed[0] = nums[0]
        robbed[1] = max(nums[0], nums[1])
        for house in range(2, n):
            robbed[house] = max(robbed[house - 1], nums[house] + robbed[house - 2])
        return robbed[-1]
