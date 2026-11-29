class Solution:
    def rob(self, nums: List[int]) -> int:
        memo = {}

        def dfs(index):
            if index >= len(nums):
                return 0

            if index in memo:
                return memo[index]

            skipCurrent = dfs(index + 1)
            robCurrent = nums[index] + dfs(index + 2)
            memo[index] = max(skipCurrent, robCurrent)
            return memo[index]

        return dfs(0)
