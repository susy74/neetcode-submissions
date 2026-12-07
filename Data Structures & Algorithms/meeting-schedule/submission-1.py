"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        if not intervals: return True
        intervals.sort(key=lambda interval: (interval.start, interval.end))
        start, end = intervals[0].start, intervals[0].end
        for interval in intervals[1:]:
            cur_start, cur_end = interval.start, interval.end
            if cur_start < end:
                return False
            else:
                end = cur_end
        return True

