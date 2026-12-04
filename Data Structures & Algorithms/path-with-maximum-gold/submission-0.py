class Solution:
    def getMaximumGold(self, grid: List[List[int]]) -> int:
        m = len(grid)
        n = len(grid[0])

        max_gold = [0]
        # ask the interviewer can we have negative values

        def backtrack(row , col , gold):
            if grid[row][col] == 0:
                return 
            
            value = grid[row][col]
            gold += value
            max_gold[0] = max(max_gold[0] , gold)
            grid[row][col] = "#"
            
            directions = [[0,1],[1,0],[-1,0],[0,-1]]
            for nR , nC in directions:
                r , c = nR + row , nC + col
                if 0 <= r < m and 0 <= c < n and grid[r][c] != "#" and  grid[r][c] != 0:
                    backtrack(r , c , gold)
            
            gold -= value
            grid[row][col] = value
            
            
        for i in range(m):
            for j in range(n):
                backtrack(i , j , 0)
        
        return max_gold[0]
