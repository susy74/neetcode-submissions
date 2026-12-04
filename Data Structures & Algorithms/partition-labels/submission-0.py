class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        H = collections.defaultdict(int)
        for i in range(len(s)):
            H[s[i]] = i
        start = end = 0
        ans = []
        for i in range(len(s)):
            end = max(H[s[i]], end)
            if i == end:
                
                ans.append(i - start + 1)
                start = end + 1
        return ans