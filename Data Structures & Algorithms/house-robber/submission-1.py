class Solution:
    def rob(self, nums: List[int]) -> int:
        memo = {}

        def dfs(index):
            # No houses left to consider
            if index >= len(nums):
                return 0

            # Return cached result if already computed
            if index in memo:
                return memo[index]

            # Option 1: Skip the current house
            skip_current = dfs(index + 1)

            # Option 2: Rob the current house and skip the next
            rob_current = nums[index] + dfs(index + 2)

            # Store the best result starting from this index
            memo[index] = max(skip_current, rob_current)

            return memo[index]

        return dfs(0)
