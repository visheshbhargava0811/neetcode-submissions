class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        L = 0
        charset = set()
        max_len = 0
        curr_len = 0

        for R in range(len(s)):
            while s[R] in charset:
                curr_len -=1
                charset.remove(s[L])
                L +=1
            charset.add(s[R])
            curr_len +=1
            max_len = max(max_len , curr_len)
        
        return max_len

        # code works but max(count.values()) makes it a O(Σ) lookup for an alphabet size  of Σ use a set for the constant lookup
        '''
        L = 0
        count = charset()
        max_len = 0
        curr_len = 0

        for R in range(len(s)):
            count[s[R]] += 1
            curr_len +=1
            while max(count.values()) > 1:
                count[s[L]] -=1
                curr_len -=1
                if count[s[L]] == 0:
                    del count[s[L]]
                L +=1
            max_len = max(max_len , curr_len)
        return max_len
        '''
            
        