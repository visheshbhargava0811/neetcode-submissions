class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        m = len(board)
        n = len(board[0])
        
        if m == 1 and n == 1:
            return board[m-1][n-1] == word

        def backtrack(r , c ,idx):
            if idx == len(word):
                return True
            
            if board[r][c] != word[idx]:
                return False
            
            letter = board[r][c]
            board[r][c] = "#" # so that we dont revisit this letter later
            
            dir = [[0,1],[1,0],[0,-1],[-1,0]]
            for nR , nC in dir:
                row , col = r + nR , c + nC
                if 0 <= row < m and 0 <= col < n:
                    if backtrack(row ,col , idx + 1):
                        return True
            
            board[r][c] = letter
            return False
            
        
        for i in range(m):
            for j in range(n):
                if backtrack(i ,j , 0):
                    return True
        
        return False
        