class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        
        digit_to_letter = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz"
        }

        if len(digits) == 0:
            return []

        res = []
        sol = []

        def dfs(i):
            if i == len(digits):
                res.append("".join(sol))
                return 
            
            for letter in digit_to_letter[digits[i]]:
                sol.append(letter)
                dfs(i + 1)
                sol.pop()
        
        dfs(0)
        return res

        

        

        