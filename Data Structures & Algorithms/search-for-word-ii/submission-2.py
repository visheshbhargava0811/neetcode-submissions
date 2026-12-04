class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:

        class Trie:
            def __init__(self):
                self.trie = {}
            
            def insert(self , word):
                d = self.trie
                for ch in word:
                    if ch not in d:
                        d[ch] = {}
                    d = d[ch]
                d['.'] = '.'

        
        trie = Trie()
        words = set(words)
        res_words = set()


        for word in words:
            trie.insert(word)
        

        def backtrack(r , c , st , curr):
            letter = board[r][c]
            st += letter
            if st in words:
                res_words.add(st)
                words.remove(st)
            
            board[r][c] = "#"
            
            directions = [[0,1],[-1,0],[1,0],[0,-1]]
            for nR , nC in directions:
                row , col = r + nR , c + nC
                if 0 <= row < m and 0 <= col < n and board[row][col] != "#" and board[row][col] in curr:
                    backtrack(row , col , st , curr[board[row][col]])
            
            board[r][c] = letter
        


        m = len(board)
        n = len(board[0])
        for i in range(m):
            for j in range(n):
                curr = trie.trie
                if board[i][j] in curr:
                    backtrack(i,j,"",curr[board[i][j]])
        

        return list(res_words)
                    
        