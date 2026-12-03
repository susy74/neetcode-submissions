class Solution:
    def canJump(self, nums: List[int]) -> bool:
        
        f = 0
        for i in range(len(nums)):
            if i > f: return False
            step = i + nums[i]
            f = max(f, step)
        return True