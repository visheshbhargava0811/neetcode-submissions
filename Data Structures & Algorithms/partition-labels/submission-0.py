class Solution:
    def partitionLabels(self, s: str) -> List[int]:

        last_occur = defaultdict(int)

        for idx , char in enumerate(s):
            last_occur[char] = idx
        
        res = []

        char_set = set()

        L = 0
        for R in range(len(s)):
            if s[R] not in char_set:
                char_set.add(s[R])
            if last_occur[s[R]] == R:
                char_set.remove(s[R])
            if len(char_set) == 0:
                res.append(R - L + 1)
                L = R + 1
        
        return res


        