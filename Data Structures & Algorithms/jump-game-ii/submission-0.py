class Solution:
    def jump(self, nums: List[int]) -> int:


        i = far = end = 0
        jumps = 0

        while i < len(nums) - 1:
            far = max(far , nums[i] + i)
            if i == end:
                end = far
                jumps += 1
            i += 1
        
        return jumps

    
    '''
    nums = [2,4,1,1,1,1] jumps = 0
            i
            e
            f
    
     nums = [2,4,1,1,1,1] jumps = 1
               i
                 e
                       f

    nums = [2,4,1,1,1,1] jumps = 2
                       i
                       e
                       f

    '''
            
            
        