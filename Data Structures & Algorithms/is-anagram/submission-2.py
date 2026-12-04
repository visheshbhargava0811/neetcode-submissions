class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        s = sorted(s)
        t = sorted(t)
        i = 0 

        while i < len(s) and i < len(t):
            if s[i] == t[i]:
                i +=1
            else : 
                return False
        return True
        

        
        