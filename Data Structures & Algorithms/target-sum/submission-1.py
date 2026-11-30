class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        s = sum(nums) - target
        n = len(nums)
        if s % 2 or s < 0: return 0
        total_c = s // 2
        dp = [[0] * (total_c + 1) for _ in range((n + 1))]
        dp[0][0] = 1
        for i in range(1, n + 1):
            cur = nums[i - 1]
            for j in range(total_c + 1):
                dp[i][j] = dp[i - 1][j]
                if j >= cur:
                    dp[i][j] += dp[i - 1][j - cur]
        return dp[n][total_c]
        
