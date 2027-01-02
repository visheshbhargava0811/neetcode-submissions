class Solution:
    def checkValidString(self, s: str) -> bool:

        global_max = 0
        temp_max = 0

        for c in s:
            if c == '(':
                global_max +=1
                temp_max += 1
            elif c == ')':
                global_max -= 1
                temp_max -=1
            else:
                global_max += 1
                temp_max -=1
            
            if global_max < 0:  # no. of ')' greater than no. of '(' and "*" combined
                return False
            if temp_max < 0: # we considered more "*" as ) so we can just alternate the consideration
                temp_max = 0
        
        return temp_max == 0
        

        