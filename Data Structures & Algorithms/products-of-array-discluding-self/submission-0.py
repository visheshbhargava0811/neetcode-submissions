class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        pre = [1] * len(nums)
        post = [1] * len(nums)

        for i in range(1 ,len(nums)):
            pre[i] = pre[i - 1] * nums[i - 1]
        
        for j in range(len(nums) - 2 , -1 , -1) :  # len(nums) - 2 because we are skipping the last element and len(nums) - 1 is the last element in the nums array
            post[j] = post[j + 1] * nums[j + 1]
        
        output = [1] * len(nums)
        
        for k in range(len(nums)):
            output[k] = pre[k] * post[k]

        return output

