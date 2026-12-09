"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals.sort(key=lambda x: x.start)
        for index in range(1, len(intervals)):
            prev = intervals[index-1]
            current = intervals[index]
            if prev.end > current.start:
                return False
        return True



