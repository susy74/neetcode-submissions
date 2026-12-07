class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        ans = []
        start= newInterval[0]
        end = newInterval[1]
        for i, (cur_s, cur_e) in enumerate(intervals):
            if cur_e < start:
                ans.append(intervals[i])
            elif cur_s > end:
                ans.append([start, end])
                ans.extend(intervals[i:])
                return ans

            else:
                start = min(start, cur_s)
                end = max(end, cur_e)
        ans.append([start, end])
        return ans

        