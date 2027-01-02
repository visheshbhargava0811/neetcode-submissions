class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:

        if sum(gas) < sum(cost): # established that a valid path does exist 
            return -1
        
        i = 0
        curr = i
        summ = 0

        while i < len(gas):
            summ += gas[i] - cost[i]
            if summ < 0:
                curr = i + 1
                summ = 0
            i += 1


        return curr
        