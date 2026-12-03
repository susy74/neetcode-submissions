class Solution:
    def jump(self, nums: List[int]) -> int:
        ans = 0
        farest = 0
        end = 0
        for i in range(len(nums) - 1):
            farest = max(farest, i + nums[i])
            if i == end:
                ans += 1
                end = farest
        return ans
