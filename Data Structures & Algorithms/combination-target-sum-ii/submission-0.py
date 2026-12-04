class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:

        nums = candidates

        nums.sort() # keep duplicat elements together 
        res = []
        sol = []

        def dfs(i , curr_sum):
            if curr_sum == target:
                res.append(sol[:])
                return 
            
            if curr_sum > target or i == len(nums):
                return 

            # pick
            sol.append(nums[i])
            dfs(i + 1, curr_sum + nums[i])
            sol.pop()
            
            # dont pick
            while i < len(nums) - 1 and nums[i] == nums[i + 1]:
                i +=1
            dfs(i + 1 , curr_sum)

            


        dfs(0 , 0)
        return res
        