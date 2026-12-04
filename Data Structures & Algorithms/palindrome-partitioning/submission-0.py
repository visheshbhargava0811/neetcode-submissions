class Solution:
    def partition(self, s: str) -> List[List[str]]:
        
        '''
        we will check the remaining string is it a palindrome or not

        for aab
        we will search for a , aa , aab
        then go down a-> a - > b, aa -> b , can prune aab because not a valid palindrome 

        '''
        

        def isPalindrome(s , l ,r):
            while l < r:
                if s[l] != s[r]:
                    return False
                l +=1
                r -=1
            return True

        
        res = []
        sol = []

        def dfs(i):
            if i == len(s):
                res.append(sol[:])
                return 
            
            for j in range(i, len(s)):
                if isPalindrome(s,i , j):
                    sol.append(s[i:j + 1])
                    dfs(j + 1)
                    sol.pop()
        


        dfs(0)
        return res
            
            
        





        