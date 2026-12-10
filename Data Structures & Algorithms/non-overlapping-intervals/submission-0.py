class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        n = len(intervals)
        if n <= 1:
            return 0

        intervals.sort(key=lambda x: x[0])
        count = 0
        prev = intervals[0][1]
        #we use the greedy approach to keep the min duration.
        for start, end in intervals[1:]:
            if start >= prev:
                prev = end
            else:
                count += 1
                prev = min(end, prev)

        return count
