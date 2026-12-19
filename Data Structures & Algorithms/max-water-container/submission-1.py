class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_water = 0
        left = 0
        right = len(heights) - 1
        while left <= right:
            height = min(heights[left], heights[right])
            area = height * (right - left)
            max_water = max(area, max_water)
            if heights[left] >= heights[right]:
                right -= 1
            else:
                left += 1

        return max_water
