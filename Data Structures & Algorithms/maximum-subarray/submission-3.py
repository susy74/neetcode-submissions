class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        ans = float('-inf')
        minl = 0
        presum = 0
        for i in range(len(nums)):
            presum += nums[i]
            ans = max(ans, presum - minl)
            minl = min(minl, presum)
          
        return ans

