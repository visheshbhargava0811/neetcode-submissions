class Solution:
    def minWindow(self, s: str, t: str) -> str:

        if len(t) > len(s) :
            return ""
        

        count_t = defaultdict(int)
        for char in t:
            count_t[char] -= 1
        
        unique_chars = len(set(t))
        found = 0

        res = ""
        min_len = float('inf')

        L = 0
        for R in range(len(s)):
            if s[R] in count_t:
                count_t[s[R]] +=1
                if count_t[s[R]] == 0:
                    found +=1
            
            while found == unique_chars:
                curr_len = R - L + 1
                if curr_len < min_len:
                    min_len = curr_len
                    res = s[L:R+1]
                if s[L] in count_t:
                    count_t[s[L]] -=1
                    if count_t[s[L]] < 0:
                        found -=1
                L +=1
                


        return res if min_len != float('inf') else ""

        