class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:

        max_triplet = [float('-inf')] * 3

        for triplet in triplets:
            if triplet[0] > target[0] or triplet[1] > target[1] or triplet[2] > target[2]:
                continue
            
            for i in range(3):
                max_triplet[i] = max(max_triplet[i] , triplet[i])


        for i in range(3):
            if  max_triplet[i] != target[i]:
                return False
        
        return True
        