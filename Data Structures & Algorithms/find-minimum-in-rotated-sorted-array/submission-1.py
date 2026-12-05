class Solution:
    def findMin(self, nums: List[int]) -> int:

        # questions is asking us to find the min in the sorted array naive approach is return min(nums) O(N) to search it up
        '''
        return min(nums)
        '''

        # binary search way

        if len(nums) == 1:
            return nums[0]

        L = 0
        R = len(nums) - 1

        while L < R:
            mid = (L + R) // 2
            if nums[mid] < nums[R]:
                R = mid
            else:
                L = mid + 1
    
        return nums[L]

        []



        