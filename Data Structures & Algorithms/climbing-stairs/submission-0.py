class Solution:
    def climbStairs(self, n: int) -> int:
        visited = {}

        def dfs(i):
            # if you are on the last step
            if i >= n:
                return 1 if i == n else 0

            # check if you already visited this step before
            if i in visited:
                return visited[i]
            # take 1 step and 2 steps
            visited[i] = dfs(i + 1) + dfs(i + 2)
            return visited[i]

        return dfs(0)  # start at the bottom of the stair case
