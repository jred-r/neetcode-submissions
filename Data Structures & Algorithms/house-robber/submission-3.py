class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums) - 1
        stolen = {}
        def steal(house):
            if house in stolen:
                return stolen[house]

            if house > n:
                return 0
            
            if house == n:
                return nums[house]
            
            #skip stealing current house
            skipCurrent = steal(house + 1)
            stealCurrent = steal(house + 2) + nums[house]
            stolen[house] = max(skipCurrent, stealCurrent)
            return stolen[house]
        
        return steal(0)
        