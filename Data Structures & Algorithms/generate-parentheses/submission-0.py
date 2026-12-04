class Solution:
    def generateParenthesis(self, n: int) -> List[str]:

        '''
        idea here is we maintain a close and openn counter close can never be greater than openn and openn can never be greater than n
        we have generated a valid solution when i == 2 * n [ one n for openn , one for close]
        '''
        
        res = []
        sol = []

        def dfs(openn , close):
            if len(sol) == 2*n:
                res.append("".join(sol))
                return 

            if openn < n:
                sol.append('(')
                dfs(openn + 1 , close)
                sol.pop()
            
            if openn > close:
                sol.append(')')
                dfs(openn , close + 1)
                sol.pop()
        

        dfs(0 , 0)
        return res