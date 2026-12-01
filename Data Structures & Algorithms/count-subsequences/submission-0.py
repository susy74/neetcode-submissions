class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        dp = collections.defaultdict(int)

        def dfs(r, c):
            if c == len(t):
                return 1
            if r == len(s):
                return 0
            
            if (r, c) in dp: return dp[(r, c)]
            dp[(r, c)] = dfs(r + 1, c)
            if s[r] == t[c]:
                dp[(r, c)] +=  dfs(r + 1, c + 1)
         
                
            return dp[(r, c)]
        dfs(0, 0)
        return max(dp.values())
                