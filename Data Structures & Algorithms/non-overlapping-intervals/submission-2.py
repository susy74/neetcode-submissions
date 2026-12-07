class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        if not intervals: return 0
        intervals.sort()
        start, end = intervals[0][1], intervals[0][1]
        ans = 0
        for cur_start, cur_end in intervals[1:]:
            if cur_start >= end:
                end = cur_end
            else:
                end = min(end, cur_end)
                ans += 1
        return ans
