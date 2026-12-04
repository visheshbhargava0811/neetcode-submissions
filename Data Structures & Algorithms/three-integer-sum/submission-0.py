class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        # O(N^2) approach with two pointers
        nums.sort()
        res = []

        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i -1]:
                continue
            L = i + 1
            R = len(nums) - 1
            while L < R:
                if nums[i] + nums[L] + nums[R] == 0:
                    res.append([nums[i] , nums[L] , nums[R]])
                    L +=1
                    R -=1
                    while L < R and nums[L] == nums[L - 1]:
                        L +=1
    
                elif nums[i] + nums[L] + nums[R] > 0:
                    R -=1
                else:
                    L +=1
        
        return res


        # O(N^3 approach)
        '''
        nums.sort()
        res = []

        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            for j in range(i + 1 , len(nums)):
                if j > i + 1 and nums[j] == nums[j - 1]:
                    continue
                for k in range(j + 1 , len(nums)):
                    if k > j  + 1 and nums[k] == nums[k - 1]:
                        continue
                    if nums[i] + nums[j] + nums[k] == 0:
                        res.append((nums[i] , nums[j] , nums[k]))
        
        return res
        '''
        