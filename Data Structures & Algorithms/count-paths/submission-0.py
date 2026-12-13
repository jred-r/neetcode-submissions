class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        memo = {}

        def travel(r, c):

            if (r, c) in memo:
                return memo[(r, c)]

            if r == m and c == n:
                return 1

            if r > m or c > n:
                return 0

            memo[(r, c)] = (travel(r + 1, c) + travel(r, c + 1))
            return memo[(r, c)]

        return travel(1, 1)
