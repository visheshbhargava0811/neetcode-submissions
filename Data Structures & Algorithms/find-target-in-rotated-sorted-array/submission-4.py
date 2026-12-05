class Solution:
    def search(self, nums: List[int], target: int) -> int:
    

        L = 0
        R = len(nums) - 1

        while L <= R:
            mid = (L + R) // 2
            if nums[mid] == target:
                return mid
            if nums[L] <= nums[mid]: # left sorted array
                if nums[mid] < target or nums[L] > target:  # search in left side
                    L = mid + 1
                else: # search in right side
                    R = mid - 1
                    
            else: # right sorted array
                if nums[mid] > target or nums[R] < target:
                    R = mid - 1
                else:
                    L = mid + 1
                    
                    
        
        return -1

        
        '''
        

        [3 4 5 6 1 2] 
        L           R
             m

        
        '''
        '''
        we will have a left sorted array and a right sorted array how do we find it if nums[mid] > nums[L] then the left part is sorted else the right part is sorted 

        left sorted array = [3 4 5 6 1 2] here mid is 5 left side is sorted
        right sorted array = [6 7 1 2 3 4] here mid is 1 so right side is sorted
        
        '''

        

        # questions to ask
        '''
        1. duplicate elements
        2. len(nums) == 1
        3. negative elements 

        '''



        