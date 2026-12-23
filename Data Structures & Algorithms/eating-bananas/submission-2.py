class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        min_speed = 1
        left, right = 1, max(piles)
        while left <= right:
            speed = (left + right) // 2
            duration = 0
            for pile in piles:
                duration += (pile + speed - 1) // speed
                if duration > h:
                    break
            # speed up
            if duration > h:
                left = speed + 1
            else:  # we can slow down
                min_speed = speed
                right = speed - 1
        return min_speed
