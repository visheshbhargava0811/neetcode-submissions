class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # row validation
        for i in range(9):
            seen = set()
            for j in range(9):
                if board[i][j] in seen:
                    return False
                elif board[i][j] != '.':
                    seen.add(board[i][j])

        # column validation
        for i in range(9):
            seen = set()
            for j in range(9):
                if board[j][i] in seen:
                    return False
                elif board[j][i] != '.':
                    seen.add(board[j][i])
    

        # grid validation

        for i in range(0 , 9 , 3):
            for j in range(0 , 9 , 3):
                seen = set()
                for row in range(3):
                    for col in range(3):
                        if board[i + row][j + col] in seen:
                            return False
                        elif board[i + row][j + col] != '.':
                            seen.add(board[i + row][j + col])
        
        return True
        