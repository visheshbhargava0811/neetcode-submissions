class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        ans = defaultdict(list) # keep this as a default dict not as a list

        for s in strs:
            count = [0] * 26
            for c in s:
                count[ord(c) - ord('a')] +=1
            tuple_count = tuple(count) 
            ans[tuple_count].append(s)
        
        return list(ans.values())

        