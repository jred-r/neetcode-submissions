class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        robbed = [0] * n
        if n == 1:
            return nums[0]
        
        if n == 2:
            return max(nums[0], nums[1])
        
        robbed[0] = nums[0]
        robbed[1] = max(nums[0], nums[1])

        for house in range(2, n):
            skip_current = robbed[house - 1]
            steal = robbed[house - 2] + nums[house]
            robbed[house] = max(skip_current, steal)
        
        return robbed[-1]
        
        