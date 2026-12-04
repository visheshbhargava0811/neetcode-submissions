class Solution:
    def majorityElement(self, nums: List[int]) -> int:

        # hashmap approach

        count = {}
        for num in nums:
            count[num] = count.get(num , 0) + 1
        
        for i , val in count.items():
            if val > len(nums) // 2:
                return i




        # sorting approach
        