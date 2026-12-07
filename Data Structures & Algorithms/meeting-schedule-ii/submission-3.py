"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        
        H = []
        intervals.sort(key=lambda interval: (interval.start, interval.end))
        for interval in intervals:
           
            if H and H[0] <= interval.start:
                heapq.heappop(H)
            heapq.heappush(H, interval.end)
        return len(H)