class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 1:
            return 1

        fist_step = 1
        second_step = 1
        current_step = 0

        for _ in range(2, n + 1):
            current_step = fist_step + second_step
            fist_step = second_step
            second_step = current_step

        return current_step
