"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals.sort(key= lambda x: x.start)
        n = len(intervals)
        for index in range(n):
            current = intervals[index]
            nxt = intervals[index+1] if index + 1 < n else None
            if nxt and current.end > nxt.start:
                return False
        return True
