class Solution:
    def canJump(self, nums: List[int]) -> bool:
        # greedy forward pass
        '''
        farthest = 0

        if len(nums) == 0:
            return True

        for i in range(len(nums) - 1):
            farthest = max(farthest , i + nums[i])
            i +=1
            if i > farthest:
                return False
        return True
        '''

        # greedy backward pass
        goal = len(nums) - 1

        for i in range(len(nums) - 2 , -1 ,-1):
            if i + nums[i] >= goal:
                goal = i
        
        return goal == 0
        