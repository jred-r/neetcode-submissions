class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        n = len(intervals)
        if n == 0:
            return [newInterval]

        left, right = 0, n - 1
        target = newInterval[0]

        # binary serach to find the point to inser the new interval.
        while left <= right:
            mid = (left + right) // 2
            if intervals[mid][0] < target:
                left = mid + 1
            else:
                right = mid - 1

        intervals.insert(left, newInterval)
        # merge the intervals.
        response = []
        for interval in intervals:
            if not response or response[-1][1] < interval[0]:
                response.append(interval)
            else:
                response[-1][1] = max(response[-1][1], interval[1])

        return response
