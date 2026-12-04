class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        s = s.replace(" ", "")
        s = re.sub(r'[^0-9A-Za-z]', '', s)
        L = 0
        R = len(s) - 1
        

        while L < R:
            if s[L] != s[R]:
                return False
            L +=1
            R -=1
        return True
            
        