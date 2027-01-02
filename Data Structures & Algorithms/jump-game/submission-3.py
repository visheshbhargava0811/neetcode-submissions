class Solution:
    def canJump(self, nums: List[int]) -> bool:

        i = 0
        farthest_idx = 0

        while i < len(nums) - 1:
            farthest_idx = max(farthest_idx, nums[i] + i)
            i += 1
            if i > farthest_idx:
                return False
    
        return True
        