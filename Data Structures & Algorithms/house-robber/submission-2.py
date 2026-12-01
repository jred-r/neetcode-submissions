class Solution:
    def rob(self, nums: List[int]) -> int:
        memo = {}
        n = len(nums) - 1

        def decide(house):
            if house >= n:
                return nums[house] if house == n else 0

            if house in memo:
                return memo[house]

            memo[house] = max(decide(house + 1), nums[house] + decide(house + 2))
            return memo[house]

        return decide(0)
