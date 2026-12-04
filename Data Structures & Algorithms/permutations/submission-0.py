class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        
        # idea here is we cant pick the same number again we want to pick the numbers in different order that they occur in nums return all possible prermutations

        res = []
        sol = []

        def dfs():
            if len(sol) == len(nums):
                res.append(sol[:])
                return 
            
            for num in nums:
                if num not in sol:
                    sol.append(num)
                    dfs()
                    sol.pop()
        


        dfs()
        return res
        