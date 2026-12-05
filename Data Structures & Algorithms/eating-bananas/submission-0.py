class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        L = 1 
        R = max(piles) # we cant eat more than this in an hour anyways due to our constraints

        while L < R:
            mid = (L + R) // 2
            hours_taken = 0
            for p in piles:
                hours_taken += math.ceil(p / mid)
            if hours_taken > h:
                L = mid + 1
            else:
                R = mid
        return L
        