class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        start, end = intervals[0][0], intervals[0][1]
        ans = []
        for i in range(1, len(intervals)):
            cur_start, cur_end = intervals[i][0], intervals[i][1]
            if cur_start <= end:
                end = max(end, cur_end)
            else:
                ans.append([start, end])
                start = cur_start
                end = cur_end
        ans.append([start, end])
        return ans

