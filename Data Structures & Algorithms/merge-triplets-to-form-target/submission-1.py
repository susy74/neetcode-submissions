class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        ans = set()
        for i in range(len(triplets)):
            t = triplets[i]
            if t[0] > target[0] or t[1] > target[1] or t[2] > target[2]:
                continue
            for idx, num in enumerate(t):
                if num == target[idx]:
                    ans.add(idx)
        return len(ans) == 3
            