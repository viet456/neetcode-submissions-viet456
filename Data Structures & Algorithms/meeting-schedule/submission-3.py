"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        if not intervals:
            return True
        intervals.sort(key=lambda x: x.start)
        base = intervals[0]
        for i in range(1, len(intervals)):
            if base.end <= intervals[i].start:
                base = Interval(base.start, intervals[i].end)
            else:
                return False
        return True

