class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        memo = {}
        def process(count):
            if count == amount:
                return 0
            
            if count > amount:
                return math.inf
            
            if count in memo:
                return memo[count]
            
            smallest = math.inf
            
            for coin in coins:
                result = 1 + process(count + coin)
                smallest = min(smallest, result)
            
            memo[count] = smallest
            return memo[count]

        answer =  process(0)
        return -1 if answer == math.inf else answer
        