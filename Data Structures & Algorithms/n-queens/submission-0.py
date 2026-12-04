class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        
        col_set = set()
        pos_set = set()
        neg_set = set()

        res = []
        queen_indices = []

        def dfs(row):
            if row == n:
                board = []
                for q in queen_indices:
                    before_queen = "." * q
                    after_queen = "." * (n - q - 1)
                    queen = before_queen + "Q" + after_queen
                    board.append(queen)
                res.append(board)
                return 
            
            for col in range(n):
                if col in col_set or (row - col) in pos_set or (row + col) in neg_set:
                    continue
                
                queen_indices.append(col)
                col_set.add(col)
                pos_set.add(row-col)
                neg_set.add(row+col)

                dfs(row + 1)

                queen_indices.remove(col)
                col_set.remove(col)
                pos_set.remove(row-col)
                neg_set.remove(row+col)


        
        dfs(0)
        return res