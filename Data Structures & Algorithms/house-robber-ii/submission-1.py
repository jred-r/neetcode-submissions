class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)

        # Only one house.
        if n == 1:
            return nums[0]

        # Since the first and last houses are adjacent,
        # consider each case separately.
        houses_without_first = nums[1:]
        houses_without_last = nums[:-1]

        def max_loot(houses, index, memo):
            if index in memo:
                return memo[index]

            if index >= len(houses):
                return 0

            # Skip current house.
            skip = max_loot(houses, index + 1, memo)

            # Rob current house and skip the next.
            rob = houses[index] + max_loot(houses, index + 2, memo)

            memo[index] = max(skip, rob)
            return memo[index]

        loot_without_first = max_loot(houses_without_first, 0, {})
        loot_without_last = max_loot(houses_without_last, 0, {})

        return max(loot_without_first, loot_without_last)
