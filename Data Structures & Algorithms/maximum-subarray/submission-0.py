class Solution:
    def maxSubArray(self, nums: List[int]) -> int:

        total_sum = float('-inf')
        curr_sum = 0

        for num in nums:
            curr_sum += num
            total_sum = max(total_sum , curr_sum)
            if curr_sum < 0:
                curr_sum = 0
        
        return total_sum

        