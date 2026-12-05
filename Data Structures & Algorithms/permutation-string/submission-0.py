class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        count_s1 = defaultdict(int)
        count_s2 = defaultdict(int)

        if len(s1) > len(s2): # cant be a permutation if s1 is larger than s2
            return False
        
        if len(s1) == 0: # if s1 is empty string then will always be a permutation
            return True
        if len(s2) == 0: # if s1 is empty string then will not be a permutation unless s1 is also empty but we have checked if its empty or not in with the previous if condition
            return False
        
        for i in range(len(s1)):
            count_s1[s1[i]] +=1
            count_s2[s2[i]] +=1
        
        if count_s1 == count_s2:
            return True
        
        L = 0
        for R in range(len(s1), len(s2)):
            count_s2[s2[L]] -= 1
            count_s2[s2[R]] += 1
            if count_s2[s2[L]] == 0:
                del count_s2[s2[L]]
            L +=1
            
            if count_s2 == count_s1:
                return True
        
        return False


        