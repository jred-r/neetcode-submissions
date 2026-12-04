class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]
        
        steal_first = nums[0]
        steal_second = max(steal_first, nums[1])
        max_stolen = steal_second
        for house in range(2, n):
            max_stolen = max(steal_second, steal_first + nums[house])
            steal_first = steal_second
            steal_second = max_stolen
        
        return max_stolen


        