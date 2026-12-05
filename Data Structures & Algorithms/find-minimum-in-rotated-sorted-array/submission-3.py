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
    
    '''

        [3 ,4 , 5 , 6 , 1 , 2]
        L       mid         R

        our two conditions nums[mid] < nums[R] : now the biggest thing that we know is okay both sides will be sorted and there will be a pivot point where it has shifted from now to find that point [ this will be min] where the element will be lesser than the one on its left if there is no such point then our first index nums[0] will be the pivot point [1,2,3,4,5,6] rotated 6 times so nums[0] 

        we compare mid with R if if mid is smaller than R what we can dedue it any number between mid and R will be larger than mid because of the sorted property mid could be the min but we need to search with R = mid and we will find it in the elft side if thats not true that means that the pivot point is somewhere to the right of it and that mid cant be min because of the fact it is greater than R that also means any element from the left of mid will also be greater than R due to the rotation nature of it so we search betwen L = mid + 1 and R

        # Questions to ask:
        1. can the array be rotated more times than length of nums
        2. can the array length be 0
        3. can there be duplicates 

    '''



        