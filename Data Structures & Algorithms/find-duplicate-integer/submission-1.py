class Solution:
    def findDuplicate(self, nums: List[int]) -> int:

        # questions to ask
        '''
        length of arr is 1
        negative numbers
        '''

        slow = nums[0]
        fast = nums[0]

        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break
        
        curr = nums[0]

        while True:
            if slow == curr:
                break
            slow = nums[slow]
            curr = nums[curr]
            
        
        return curr
        