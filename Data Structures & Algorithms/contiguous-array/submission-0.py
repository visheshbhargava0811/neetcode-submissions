class Solution:
    def findMaxLength(self, nums: List[int]) -> int:

        diff = 0
        count = {}
        count[0] = -1
        res = 0

        for idx ,  num in enumerate(nums):
            if num == 0:
                diff -=1
            else:
                diff += 1
            
            if diff in count:
                res = max(res , idx - count[diff] )
            else:
                count[diff] = idx
        
        return res
        


        
