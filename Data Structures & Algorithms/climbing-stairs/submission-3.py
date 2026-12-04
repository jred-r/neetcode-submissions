class Solution:
    def climbStairs(self, n: int) -> int:
        if n < 1:
            return 1

        stairs = [0] * (n + 1)
        stairs[0] = 1
        stairs[1] = 1
        for stair in range(2, n + 1):
            stairs[stair] = stairs[stair - 1] + stairs[stair - 2]
        return stairs[n]
