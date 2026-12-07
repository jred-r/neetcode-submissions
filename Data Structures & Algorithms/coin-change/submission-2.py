class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        
        memo = {}
        def solve(total):
            smallest = math.inf
            if total in memo:
                return memo[total]

            if total == amount:
                return 0

            if total > amount:
                return math.inf
            
            for coin in coins:
                smallest = min(smallest, 1 + solve(coin + total))
            
            memo[total] = smallest
            
            return memo[total]

        
        answer = solve(0)
        
        return -1 if answer == math.inf else answer

        