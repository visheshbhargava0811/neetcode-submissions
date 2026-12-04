class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:

        res = []
        sol = []

        def dfs(i , curr_sum):
            if curr_sum == target:
                res.append(sol[:])
                return 
            
            if curr_sum > target or i == len(nums): # we went over the target or all elements are already used in our search
                return 
            
            # pick 
            sol.append(nums[i])
            dfs(i, curr_sum + nums[i])
            sol.pop()

            # dont pick
            dfs(i + 1 , curr_sum)
        

        dfs(0 , 0)
        return res
        