class Solution:
    def canJump(self, nums: List[int]) -> bool:
        n = len(nums)
        #start at the last step.
        goal = n - 1
        #iterate back from the last step.
        for index in range(n-2, -1, -1):
            if index + nums[index] >= goal:
                goal = index
        return goal == 0

